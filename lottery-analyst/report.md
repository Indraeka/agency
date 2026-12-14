# OLG Lotto Max, Lotto 6/49 & Daily Grand - analyst report

Generated 2026-12-14 by `analyze.py` from `data/*.csv` (refresh with `fetch.py`).

**Read this first.** Of 25 pattern statistics, 1 fall outside the fair-draw range at p<0.05 (about 1.2 expected from noise alone): Lotto Max: Frequency chi-square (are some numbers favoured?) (p=0.02). No strategy back-tests better than chance. Unless a strategy is flagged above, Set A has the same chance of winning as any other ticket. Set B also has the same chance of winning, but is built so that a win is less likely to be split.

## Lotto Max

- Draws analysed: **323** (2023-11-10 to 2026-12-11), 7 main numbers from 1-52
- Pool changed from 50 to 52 numbers on 2026-04-14; all statistics are exposure-adjusted for it
- Jackpot odds per line: 1 in 133,784,560

### Picks for the 2026-12-15 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **06 11 25 28 30 43 50** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **35 40 44 47 49 51 52** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 27.77 | 29.79 - 63.35 | 0.02 (!) |
| Most extreme hot/cold number, |z| | 2.23 | 1.80 - 3.57 | 0.51 |
| Numbers repeated from previous draw (avg) | 1.01 | 0.88 - 1.06 | 0.39 |
| Most frequent pair, times drawn together | 15.00 | 13.00 - 17.00 | 0.88 |
| Average sum of main numbers | 180.31 | 175.97 - 184.07 | 0.87 |
| Spread (SD) of sums | 34.83 | 33.49 - 38.84 | 0.33 |
| Average count of odd numbers | 3.38 | 3.37 - 3.63 | 0.10 |
| Share of draws with a consecutive pair | 0.59 | 0.56 - 0.67 | 0.45 |

1 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 6   55x  z=+1.63  ########################
36   54x  z=+1.47  ########################
28   52x  z=+1.15  #######################
 4   51x  z=+0.99  ######################
 7   51x  z=+0.99  ######################
22   51x  z=+0.99  ######################
34   51x  z=+0.99  ######################
43   51x  z=+0.99  ######################
```

Cold numbers (drawn less than expected):

```
17   31x  z=-2.23  ##############
42   36x  z=-1.42  ################
27   36x  z=-1.42  ################
26   37x  z=-1.26  ################
15   39x  z=-0.94  #################
49   40x  z=-0.78  #################
37   40x  z=-0.78  #################
19   40x  z=-0.78  #################
```

Most overdue (draws since last seen): 18 (27), 12 (19), 1 (13), 26 (13), 35 (12), 7 (11), 16 (11), 30 (11)

Most frequent pairs: 22-46 (15x), 6-43 (14x), 28-32 (12x), 6-30 (12x), 5-34 (12x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 223 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.964 | 0.968 | -0.07 | 4 of 7 |
| cold | 1.058 | 0.968 | +1.57 | 4 of 7 |
| overdue | 1.000 | 0.968 | +0.56 | 3 of 7 |
| ensemble | 0.933 | 0.968 | -0.62 | 4 of 7 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Lotto 6/49

- Draws analysed: **323** (2023-11-11 to 2026-12-12), 6 main numbers from 1-49
- Jackpot odds per line: 1 in 13,983,816

### Picks for the 2026-12-16 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **09 18 28 37 41 46** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **20 35 40 43 48 49** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 35.00 | 26.90 - 61.54 | 0.37 |
| Most extreme hot/cold number, |z| | 2.11 | 1.79 - 3.47 | 0.39 |
| Numbers repeated from previous draw (avg) | 0.74 | 0.65 - 0.82 | 0.93 |
| Most frequent pair, times drawn together | 11.00 | 10.00 - 14.00 | 0.61 |
| Average sum of main numbers | 151.10 | 146.44 - 153.53 | 0.53 |
| Spread (SD) of sums | 31.75 | 30.39 - 35.13 | 0.43 |
| Average count of odd numbers | 3.12 | 2.93 - 3.18 | 0.38 |
| Share of draws with a consecutive pair | 0.49 | 0.44 - 0.55 | 0.97 |

0 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 9   52x  z=+2.11  ########################
39   52x  z=+2.11  ########################
41   48x  z=+1.43  ######################
42   48x  z=+1.43  ######################
46   48x  z=+1.43  ######################
28   46x  z=+1.09  #####################
37   46x  z=+1.09  #####################
49   46x  z=+1.09  #####################
```

Cold numbers (drawn less than expected):

```
47   28x  z=-1.96  #############
31   30x  z=-1.62  ##############
19   30x  z=-1.62  ##############
43   31x  z=-1.45  ##############
24   32x  z=-1.28  ###############
 6   34x  z=-0.94  ################
38   35x  z=-0.77  ################
32   35x  z=-0.77  ################
```

Most overdue (draws since last seen): 14 (27), 48 (25), 13 (24), 7 (20), 45 (18), 5 (16), 29 (14), 18 (13)

Most frequent pairs: 18-39 (11x), 46-49 (10x), 39-41 (10x), 28-42 (10x), 26-35 (10x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 223 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.762 | 0.735 | +0.54 | 3 of 6 |
| cold | 0.767 | 0.735 | +0.63 | 3 of 6 |
| overdue | 0.726 | 0.735 | -0.16 | 3 of 6 |
| ensemble | 0.767 | 0.735 | +0.63 | 3 of 6 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Daily Grand

- Draws analysed: **325** (2023-11-02 to 2026-12-10), 5 main numbers from 1-49
- Jackpot odds per line: 1 in 13,348,188

### Picks for the 2026-12-14 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **06 25 36 37 42 + Grand Number 6** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **30 40 44 45 49 + Grand Number 3** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 50.02 | 27.76 - 63.40 | 0.50 |
| Most extreme hot/cold number, |z| | 2.90 | 1.80 - 3.45 | 0.42 |
| Numbers repeated from previous draw (avg) | 0.47 | 0.44 - 0.58 | 0.26 |
| Most frequent pair, times drawn together | 9.00 | 8.00 - 12.00 | 1.00 |
| Average sum of main numbers | 127.84 | 121.74 - 128.40 | 0.10 |
| Spread (SD) of sums | 30.06 | 28.05 - 32.35 | 0.91 |
| Average count of odd numbers | 2.60 | 2.44 - 2.67 | 0.44 |
| Share of draws with a consecutive pair | 0.33 | 0.31 - 0.41 | 0.30 |
| Grand Number frequency chi-square | 8.44 | 1.20 - 14.60 | 0.43 |

0 of 9 statistics fall outside the fair-draw range at p<0.05 (about 0.5 expected by chance alone).

Hot numbers (drawn more than expected):

```
37   49x  z=+2.90  ########################
42   49x  z=+2.90  ########################
 5   40x  z=+1.25  ####################
25   40x  z=+1.25  ####################
18   39x  z=+1.07  ###################
33   39x  z=+1.07  ###################
36   39x  z=+1.07  ###################
45   39x  z=+1.07  ###################
```

Cold numbers (drawn less than expected):

```
40   20x  z=-2.41  ##########
15   23x  z=-1.86  ###########
 4   23x  z=-1.86  ###########
38   24x  z=-1.68  ############
 9   24x  z=-1.68  ############
26   25x  z=-1.50  ############
34   26x  z=-1.31  #############
16   27x  z=-1.13  #############
```

Most overdue (draws since last seen): 4 (35), 15 (33), 23 (29), 31 (26), 19 (25), 6 (22), 42 (19), 1 (18)

Most frequent pairs: 37-42 (9x), 28-42 (9x), 25-42 (9x), 21-37 (9x), 35-45 (8x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 225 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.551 | 0.510 | +0.95 | 2 of 5 |
| cold | 0.480 | 0.510 | -0.70 | 2 of 5 |
| overdue | 0.547 | 0.510 | +0.84 | 2 of 5 |
| ensemble | 0.551 | 0.510 | +0.95 | 2 of 5 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

