# OLG Lotto Max, Lotto 6/49 & Daily Grand - analyst report

Generated 2026-12-18 by `analyze.py` from `data/*.csv` (refresh with `fetch.py`).

**Read this first.** Of 25 pattern statistics, 1 fall outside the fair-draw range at p<0.05 (about 1.2 expected from noise alone): Lotto Max: Frequency chi-square (are some numbers favoured?) (p=0.03). No strategy back-tests better than chance. Unless a strategy is flagged above, Set A has the same chance of winning as any other ticket. Set B also has the same chance of winning, but is built so that a win is less likely to be split.

## Lotto Max

- Draws analysed: **324** (2023-11-10 to 2026-12-15), 7 main numbers from 1-52
- Pool changed from 50 to 52 numbers on 2026-04-14; all statistics are exposure-adjusted for it
- Jackpot odds per line: 1 in 133,784,560

### Picks for the 2026-12-18 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **04 06 11 28 30 43 50** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **36 40 44 46 49 51 52** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 27.78 | 28.93 - 63.55 | 0.03 (!) |
| Most extreme hot/cold number, |z| | 2.25 | 1.77 - 3.54 | 0.53 |
| Numbers repeated from previous draw (avg) | 1.02 | 0.88 - 1.07 | 0.36 |
| Most frequent pair, times drawn together | 15.00 | 13.00 - 17.00 | 0.87 |
| Average sum of main numbers | 180.53 | 176.07 - 184.11 | 0.82 |
| Spread (SD) of sums | 34.99 | 33.50 - 38.75 | 0.40 |
| Average count of odd numbers | 3.38 | 3.36 - 3.63 | 0.09 |
| Share of draws with a consecutive pair | 0.59 | 0.56 - 0.66 | 0.50 |

1 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 6   55x  z=+1.61  ########################
36   54x  z=+1.45  ########################
28   52x  z=+1.13  #######################
34   52x  z=+1.13  #######################
 4   51x  z=+0.97  ######################
 7   51x  z=+0.97  ######################
22   51x  z=+0.97  ######################
43   51x  z=+0.97  ######################
```

Cold numbers (drawn less than expected):

```
17   31x  z=-2.25  ##############
42   36x  z=-1.44  ################
27   36x  z=-1.44  ################
26   37x  z=-1.28  ################
15   39x  z=-0.96  #################
49   40x  z=-0.80  #################
37   40x  z=-0.80  #################
19   40x  z=-0.80  #################
```

Most overdue (draws since last seen): 18 (28), 12 (20), 1 (14), 26 (14), 7 (12), 16 (12), 30 (12), 43 (11)

Most frequent pairs: 22-46 (15x), 6-43 (14x), 28-32 (12x), 6-30 (12x), 5-34 (12x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 224 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.964 | 0.968 | -0.07 | 4 of 7 |
| cold | 1.058 | 0.968 | +1.57 | 4 of 7 |
| overdue | 1.000 | 0.968 | +0.56 | 3 of 7 |
| ensemble | 0.933 | 0.968 | -0.61 | 4 of 7 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Lotto 6/49

- Draws analysed: **324** (2023-11-11 to 2026-12-16), 6 main numbers from 1-49
- Jackpot odds per line: 1 in 13,983,816

### Picks for the 2026-12-19 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **09 18 37 39 41 46** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **30 32 40 42 43 48** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 35.21 | 27.95 - 62.33 | 0.39 |
| Most extreme hot/cold number, |z| | 2.26 | 1.81 - 3.50 | 0.70 |
| Numbers repeated from previous draw (avg) | 0.74 | 0.65 - 0.82 | 1.00 |
| Most frequent pair, times drawn together | 12.00 | 10.98 - 14.00 | 1.00 |
| Average sum of main numbers | 151.13 | 146.45 - 153.55 | 0.51 |
| Spread (SD) of sums | 31.71 | 30.38 - 35.10 | 0.43 |
| Average count of odd numbers | 3.12 | 2.94 - 3.19 | 0.37 |
| Share of draws with a consecutive pair | 0.49 | 0.44 - 0.55 | 0.91 |

0 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
39   53x  z=+2.26  ########################
 9   52x  z=+2.09  ########################
41   48x  z=+1.41  ######################
42   48x  z=+1.41  ######################
46   48x  z=+1.41  ######################
28   46x  z=+1.07  #####################
37   46x  z=+1.07  #####################
49   46x  z=+1.07  #####################
```

Cold numbers (drawn less than expected):

```
47   28x  z=-1.98  #############
31   30x  z=-1.64  ##############
19   30x  z=-1.64  ##############
43   32x  z=-1.30  ##############
24   32x  z=-1.30  ##############
 6   34x  z=-0.96  ###############
38   35x  z=-0.79  ################
12   35x  z=-0.79  ################
```

Most overdue (draws since last seen): 14 (28), 48 (26), 13 (25), 7 (21), 45 (19), 5 (17), 29 (15), 31 (11)

Most frequent pairs: 18-39 (12x), 3-39 (11x), 46-49 (10x), 39-41 (10x), 28-42 (10x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 224 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.759 | 0.735 | +0.48 | 3 of 6 |
| cold | 0.768 | 0.735 | +0.65 | 3 of 6 |
| overdue | 0.723 | 0.735 | -0.23 | 3 of 6 |
| ensemble | 0.768 | 0.735 | +0.65 | 3 of 6 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Daily Grand

- Draws analysed: **327** (2023-11-02 to 2026-12-17), 5 main numbers from 1-49
- Jackpot odds per line: 1 in 13,348,188

### Picks for the 2026-12-21 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **05 30 36 37 42 + Grand Number 2** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **20 40 41 43 46 + Grand Number 6** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 51.05 | 28.69 - 63.82 | 0.43 |
| Most extreme hot/cold number, |z| | 2.86 | 1.76 - 3.59 | 0.46 |
| Numbers repeated from previous draw (avg) | 0.47 | 0.44 - 0.58 | 0.24 |
| Most frequent pair, times drawn together | 9.00 | 8.00 - 12.00 | 1.00 |
| Average sum of main numbers | 127.80 | 121.65 - 128.24 | 0.09 |
| Spread (SD) of sums | 30.01 | 28.06 - 32.34 | 0.85 |
| Average count of odd numbers | 2.60 | 2.43 - 2.67 | 0.42 |
| Share of draws with a consecutive pair | 0.33 | 0.31 - 0.41 | 0.28 |
| Grand Number frequency chi-square | 8.68 | 1.19 - 14.59 | 0.39 |

0 of 9 statistics fall outside the fair-draw range at p<0.05 (about 0.5 expected by chance alone).

Hot numbers (drawn more than expected):

```
37   49x  z=+2.86  ########################
42   49x  z=+2.86  ########################
 5   40x  z=+1.21  ####################
18   40x  z=+1.21  ####################
25   40x  z=+1.21  ####################
36   40x  z=+1.21  ####################
33   39x  z=+1.03  ###################
45   39x  z=+1.03  ###################
```

Cold numbers (drawn less than expected):

```
40   20x  z=-2.44  ##########
15   23x  z=-1.89  ###########
 4   23x  z=-1.89  ###########
38   24x  z=-1.71  ############
 9   24x  z=-1.71  ############
26   25x  z=-1.53  ############
34   26x  z=-1.35  #############
16   27x  z=-1.16  #############
```

Most overdue (draws since last seen): 4 (37), 15 (35), 31 (28), 19 (27), 42 (21), 1 (20), 38 (19), 43 (18)

Most frequent pairs: 37-42 (9x), 28-42 (9x), 25-42 (9x), 21-37 (9x), 35-45 (8x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 227 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.559 | 0.510 | +1.15 | 3 of 5 |
| cold | 0.476 | 0.510 | -0.80 | 2 of 5 |
| overdue | 0.546 | 0.510 | +0.84 | 2 of 5 |
| ensemble | 0.559 | 0.510 | +1.15 | 2 of 5 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

