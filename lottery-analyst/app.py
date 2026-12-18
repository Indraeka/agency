#!/usr/bin/env python3
"""Local web interface for the lottery analyst.

    python3 app.py            starts the server and opens the page in your browser
                              (or double-click start.bat / start.command)

Buttons on the page call this server, which runs the same code as the CLI:
  Refresh results  -> fetch.refresh()        adds draws published since last time
  Generate numbers -> analyze.make_picks()   two sets per game for the next draw

Everything stays on this machine; the only outbound traffic is the results
download during a refresh.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import threading
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import analyze
import fetch

HERE = Path(__file__).parent
HISTORY = HERE / "history.json"
PRIZES = HERE / "data" / "prizes.json"  # published prize breakdowns, by game and draw date
LOCK = threading.Lock()
EVIDENCE_CACHE: dict = {}


def load_history() -> list:
    return json.loads(HISTORY.read_text()) if HISTORY.exists() else []


def load_prizes() -> dict:
    return json.loads(PRIZES.read_text()) if PRIZES.exists() else {}


def update_prizes() -> None:
    """Download prize breakdowns for drawn dates in the track record that lack one."""
    prizes = load_prizes()
    drawn = {g: set(analyze.load(g)[0]) for g in analyze.GAMES}
    changed = False
    for h in load_history():
        g, d = h["game"], h["draw_date"]
        if d in drawn[g] and not prizes.get(g, {}).get(d):
            try:
                tiers = fetch.fetch_prizes(g, d)
            except Exception:  # noqa: BLE001 - prizes are optional; matches still show
                continue
            if tiers:
                prizes.setdefault(g, {})[d] = tiers
                changed = True
    if changed:
        PRIZES.write_text(json.dumps(prizes, indent=1, sort_keys=True) + "\n")


# Prizes that never change, used when a draw's published breakdown can't be
# downloaded. None marks a tier whose amount varies by draw (pool shares).
# (matches, extra number hit) -> prize; any combination not listed wins nothing.
FIXED_PRIZES = {
    "lotto649": {(6, False): None, (5, True): None, (5, False): None, (4, False): None,
                 (3, False): "$10", (2, True): "$5", (2, False): "Free Play"},
    "lottomax": {(7, False): None, (6, True): None, (6, False): None, (5, True): None,
                 (5, False): None, (4, True): None, (4, False): "$20", (3, True): "$20",
                 (3, False): "Free Play"},
    "dailygrand": {(5, True): "$1,000 a day for life", (5, False): "$25,000 a year for life",
                   (4, True): "$1,000", (4, False): "$500", (3, True): "$100", (3, False): "$20",
                   (2, True): "$10", (1, True): "$4", (0, True): "Free Play"},
}


def _tidy(prize: str) -> str:
    if prize.lower().startswith("free"):
        return "Free Play"
    return prize[:-3] if prize.endswith(".00") else prize


def prize_for(game: str, tiers: list | None, matches: int, extra_hit: bool) -> str | None:
    """Prize text for a line, "" for no prize, None if it depends on a breakdown not loaded yet."""
    if tiers:
        table = {(t["match"], t["extra"]): t["prize"] for t in tiers}
    else:
        table = FIXED_PRIZES[game]
    keys = [(matches, True), (matches, False)] if extra_hit else [(matches, False)]
    for key in keys:
        if key in table:
            return None if table[key] is None else _tidy(table[key])
    return ""


def state() -> dict:
    today = dt.date.today()
    games, results = {}, {}
    for gid, cfg in analyze.GAMES.items():
        dates, main, bonus, pools = analyze.load(gid)
        results[gid] = {d: (set(m.tolist()), int(b)) for d, m, b in zip(dates, main, bonus)}
        games[gid] = {
            "label": cfg["label"],
            "k": cfg["k"],
            "pool": int(pools[-1]),
            "extra": cfg.get("extra"),
            "draws": len(dates),
            "first": dates[0],
            "last": dates[-1],
            "next_draw": analyze.next_draw(dates[-1], cfg["weekdays"], today),
            "recent": [
                {"date": d, "main": m.tolist(), "bonus": int(b)}
                for d, m, b in list(zip(dates, main, bonus))[-6:][::-1]
            ],
        }
    history = []
    prizes = load_prizes()
    for h in load_history():
        entry = dict(h, label=analyze.GAMES[h["game"]]["label"], drawn=None)
        hit = results[h["game"]].get(h["draw_date"])
        if hit:
            drawn, bonus = hit
            entry["drawn"] = {"main": sorted(drawn), "bonus": bonus}
            for key in ("set_a", "set_b"):
                entry[f"{key}_matches"] = len(drawn.intersection(h[key]))
                entry[f"{key}_bonus"] = bonus in h[key]
            if "extra_a" in h:  # the extra number is its own pick, not one of the main numbers
                entry["set_a_bonus"], entry["set_b_bonus"] = h["extra_a"] == bonus, h["extra_b"] == bonus
            tiers = prizes.get(h["game"], {}).get(h["draw_date"])
            for key in ("set_a", "set_b"):
                entry[f"{key}_prize"] = prize_for(h["game"], tiers, entry[f"{key}_matches"], entry[f"{key}_bonus"])
        history.append(entry)
    history.sort(key=lambda e: (e["draw_date"], e["game"]), reverse=True)
    return {"today": today.isoformat(), "games": games, "history": history}


def generate(variants: dict) -> dict:
    """Make picks for the requested games and remember them (one entry per game and draw).

    variants[game] = 0 gives the default pair; higher numbers give alternatives.
    """
    history = load_history()
    picks = {}
    for gid in analyze.GAMES:
        if gid not in variants:  # only the games asked for; saved pairs of the others stay
            continue
        variant = max(0, min(int(variants[gid]), 10**6))
        p = analyze.make_picks(gid, "" if variant == 0 else str(variant))
        picks[gid] = p
        history = [h for h in history if not (h["game"] == gid and h["draw_date"] == p["next_draw"])]
        history.append({
            "game": gid, "draw_date": p["next_draw"], "variant": variant,
            "set_a": p["set_a"], "set_b": p["set_b"],
            **{k: p[k] for k in ("extra_a", "extra_b") if k in p},
            "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        })
    HISTORY.write_text(json.dumps(history, indent=1) + "\n")
    return picks


def evidence(sims: int) -> dict:
    out = {}
    for gid in analyze.GAMES:
        key = (gid, analyze.load(gid)[0][-1])
        if key not in EVIDENCE_CACHE:
            res, _ = analyze.run_game(gid, sims, "", dt.date.today())
            if len(EVIDENCE_CACHE) > 8:
                EVIDENCE_CACHE.clear()
            EVIDENCE_CACHE[key] = {k: res[k] for k in ("tests", "backtest", "hot", "cold", "overdue", "jackpot_odds")}
        out[gid] = EVIDENCE_CACHE[key]
    return out


class Handler(BaseHTTPRequestHandler):
    sims = 1000

    def send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, obj, code: int = 200) -> None:
        self.send(code, json.dumps(obj).encode(), "application/json")

    def guarded(self, fn) -> None:
        try:
            with LOCK:
                self.send_json(fn())
        except Exception as exc:  # noqa: BLE001 - report any failure to the page
            traceback.print_exc()
            self.send_json({"error": f"{type(exc).__name__}: {exc}"}, 500)

    def do_GET(self) -> None:  # noqa: N802
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self.send(200, (HERE / "ui.html").read_bytes(), "text/html; charset=utf-8")
        elif path == "/api/state":
            self.guarded(state)
        elif path == "/api/evidence":
            self.guarded(lambda: evidence(self.sims))
        else:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            body = {}
        if self.path == "/api/refresh":
            def do_refresh():
                summary = fetch.refresh(log=lambda *_: None)
                update_prizes()
                return {"refresh": summary, "state": state()}
            self.guarded(do_refresh)
        elif self.path == "/api/generate":
            variants = body.get("variants") if isinstance(body.get("variants"), dict) else {}
            self.guarded(lambda: {"picks": generate(variants), "state": state()})
        else:
            self.send_json({"error": "not found"}, 404)

    def log_message(self, fmt, *args) -> None:
        if "/api/" in (args[0] if args else ""):
            super().log_message(fmt, *args)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8649)
    ap.add_argument("--sims", type=int, default=1000, help="fair-draw simulations for the evidence panel")
    ap.add_argument("--no-open", action="store_true", help="do not open the browser automatically")
    args = ap.parse_args()
    Handler.sims = args.sims
    server = None
    for port in range(args.port, args.port + 20):  # skip ports that are already taken
        try:
            server = ThreadingHTTPServer((args.host, port), Handler)
            break
        except OSError:
            continue
    if server is None:
        raise SystemExit(f"No free port between {args.port} and {args.port + 19}.")
    url = f"http://{args.host}:{server.server_port}"
    print(f"Lottery analyst running at {url}")
    print("Keep this window open while you use the page. Close it (or press Ctrl+C) to stop.")
    if not args.no_open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
