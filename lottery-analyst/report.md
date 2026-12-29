# OLG Lotto Max, Lotto 6/49 & Daily Grand - analyst report

Generated 2026-12-29 by `analyze.py` from `data/*.csv` (refresh with `fetch.py`).

**Read this first.** Of 25 pattern statistics, 1 fall outside the fair-draw range at p<0.05 (about 1.2 expected from noise alone): Lotto Max: Frequency chi-square (are some numbers favoured?) (p=0.03). No strategy back-tests better than chance. Unless a strategy is flagged above, Set A has the same chance of winning as any other ticket. Set B also has the same chance of winning, but is built so that a win is less likely to be split.

## Lotto Max

- Draws analysed: **327** (2023-11-10 to 2026-12-25), 7 main numbers from 1-52
- Pool changed from 50 to 52 numbers on 2026-04-14; all statistics are exposure-adjusted for it
- Jackpot odds per line: 1 in 133,784,560

### Picks for the 2026-12-29 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **06 10 11 28 32 43 50** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **34 40 42 47 49 51 52** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 28.04 | 29.71 - 64.01 | 0.03 (!) |
| Most extreme hot/cold number, |z| | 2.30 | 1.82 - 3.46 | 0.65 |
| Numbers repeated from previous draw (avg) | 1.03 | 0.88 - 1.06 | 0.22 |
| Most frequent pair, times drawn together | 15.00 | 13.00 - 17.00 | 0.96 |
| Average sum of main numbers | 180.30 | 176.10 - 183.92 | 0.90 |
| Spread (SD) of sums | 35.14 | 33.54 - 38.78 | 0.44 |
| Average count of odd numbers | 3.39 | 3.37 - 3.64 | 0.11 |
| Share of draws with a consecutive pair | 0.59 | 0.56 - 0.67 | 0.49 |

1 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 6   55x  z=+1.54  ########################
36   54x  z=+1.38  ########################
28   52x  z=+1.06  #######################
32   52x  z=+1.06  #######################
34   52x  z=+1.06  #######################
50   52x  z=+1.06  #######################
 3   51x  z=+0.90  ######################
 4   51x  z=+0.90  ######################
```

Cold numbers (drawn less than expected):

```
17   31x  z=-2.30  ##############
42   36x  z=-1.50  ################
27   36x  z=-1.50  ################
26   37x  z=-1.34  ################
37   40x  z=-0.86  #################
19   40x  z=-0.86  #################
13   40x  z=-0.86  #################
49   41x  z=-0.70  ##################
```

Most overdue (draws since last seen): 18 (31), 12 (23), 1 (17), 26 (17), 7 (15), 30 (15), 43 (14), 48 (14)

Most frequent pairs: 22-46 (15x), 6-43 (14x), 45-49 (12x), 28-32 (12x), 25-31 (12x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 227 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.965 | 0.968 | -0.05 | 4 of 7 |
| cold | 1.053 | 0.968 | +1.50 | 4 of 7 |
| overdue | 0.991 | 0.968 | +0.41 | 3 of 7 |
| ensemble | 0.925 | 0.968 | -0.75 | 4 of 7 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Lotto 6/49

- Draws analysed: **327** (2023-11-11 to 2026-12-26), 6 main numbers from 1-49
- Jackpot odds per line: 1 in 13,983,816

### Picks for the 2026-12-30 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **09 20 28 37 41 46** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **30 38 40 43 47 48** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 34.56 | 27.81 - 62.09 | 0.32 |
| Most extreme hot/cold number, |z| | 2.19 | 1.85 - 3.54 | 0.52 |
| Numbers repeated from previous draw (avg) | 0.74 | 0.65 - 0.82 | 1.00 |
| Most frequent pair, times drawn together | 12.00 | 11.00 - 15.00 | 1.00 |
| Average sum of main numbers | 151.26 | 146.44 - 153.55 | 0.50 |
| Spread (SD) of sums | 31.62 | 30.31 - 35.12 | 0.35 |
| Average count of odd numbers | 3.12 | 2.94 - 3.19 | 0.40 |
| Share of draws with a consecutive pair | 0.49 | 0.44 - 0.55 | 0.88 |

0 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
39   53x  z=+2.19  ########################
 9   52x  z=+2.02  ########################
41   49x  z=+1.51  ######################
42   48x  z=+1.34  ######################
46   48x  z=+1.34  ######################
28   46x  z=+1.01  #####################
37   46x  z=+1.01  #####################
49   46x  z=+1.01  #####################
```

Cold numbers (drawn less than expected):

```
47   28x  z=-2.03  #############
31   30x  z=-1.69  ##############
19   30x  z=-1.69  ##############
24   32x  z=-1.36  ##############
43   34x  z=-1.02  ###############
 6   34x  z=-1.02  ###############
 1   35x  z=-0.85  ################
40   36x  z=-0.68  ################
```

Most overdue (draws since last seen): 14 (31), 13 (28), 7 (24), 5 (20), 31 (14), 2 (13), 34 (13), 40 (13)

Most frequent pairs: 18-39 (12x), 3-39 (11x), 46-49 (10x), 39-41 (10x), 28-42 (10x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 227 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.762 | 0.735 | +0.54 | 3 of 6 |
| cold | 0.767 | 0.735 | +0.63 | 3 of 6 |
| overdue | 0.722 | 0.735 | -0.24 | 3 of 6 |
| ensemble | 0.771 | 0.735 | +0.72 | 3 of 6 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Daily Grand

- Draws analysed: **330** (2023-11-02 to 2026-12-28), 5 main numbers from 1-49
- Jackpot odds per line: 1 in 13,348,188

### Picks for the 2026-12-31 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **05 25 36 37 42 + Grand Number 2** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **30 40 43 47 48 + Grand Number 6** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 51.58 | 28.23 - 63.99 | 0.39 |
| Most extreme hot/cold number, |z| | 2.79 | 1.76 - 3.51 | 0.56 |
| Numbers repeated from previous draw (avg) | 0.47 | 0.44 - 0.58 | 0.22 |
| Most frequent pair, times drawn together | 9.00 | 8.00 - 12.00 | 0.94 |
| Average sum of main numbers | 127.96 | 121.86 - 128.21 | 0.07 |
| Spread (SD) of sums | 29.93 | 28.08 - 32.38 | 0.78 |
| Average count of odd numbers | 2.59 | 2.43 - 2.67 | 0.50 |
| Share of draws with a consecutive pair | 0.33 | 0.31 - 0.41 | 0.25 |
| Grand Number frequency chi-square | 7.95 | 1.25 - 14.40 | 0.46 |

0 of 9 statistics fall outside the fair-draw range at p<0.05 (about 0.5 expected by chance alone).

Hot numbers (drawn more than expected):

```
37   49x  z=+2.79  ########################
42   49x  z=+2.79  ########################
 5   41x  z=+1.33  ####################
36   41x  z=+1.33  ####################
18   40x  z=+1.15  ####################
25   40x  z=+1.15  ####################
 6   39x  z=+0.97  ###################
33   39x  z=+0.97  ###################
```

Cold numbers (drawn less than expected):

```
40   20x  z=-2.49  ##########
15   23x  z=-1.94  ###########
 4   23x  z=-1.94  ###########
38   24x  z=-1.76  ############
 9   24x  z=-1.76  ############
26   26x  z=-1.40  #############
34   27x  z=-1.21  #############
16   27x  z=-1.21  #############
```

Most overdue (draws since last seen): 4 (40), 15 (38), 42 (24), 1 (23), 38 (22), 43 (21), 17 (19), 25 (19)

Most frequent pairs: 37-42 (9x), 28-42 (9x), 25-42 (9x), 21-37 (9x), 35-45 (8x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 230 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.557 | 0.510 | +1.08 | 3 of 5 |
| cold | 0.470 | 0.510 | -0.95 | 2 of 5 |
| overdue | 0.548 | 0.510 | +0.88 | 2 of 5 |
| ensemble | 0.557 | 0.510 | +1.08 | 2 of 5 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

