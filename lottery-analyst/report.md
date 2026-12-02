# OLG Lotto Max, Lotto 6/49 & Daily Grand - analyst report

Generated 2026-12-02 by `analyze.py` from `data/*.csv` (refresh with `fetch.py`).

**Read this first.** Of 25 pattern statistics, 1 fall outside the fair-draw range at p<0.05 (about 1.2 expected from noise alone): Lotto Max: Frequency chi-square (are some numbers favoured?) (p=0.03). No strategy back-tests better than chance. Unless a strategy is flagged above, Set A has the same chance of winning as any other ticket. Set B also has the same chance of winning, but is built so that a win is less likely to be split.

## Lotto Max

- Draws analysed: **320** (2023-11-10 to 2026-12-01), 7 main numbers from 1-52
- Pool changed from 50 to 52 numbers on 2026-04-14; all statistics are exposure-adjusted for it
- Jackpot odds per line: 1 in 133,784,560

### Picks for the 2026-12-04 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **04 06 07 30 43 50 52** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **34 36 40 44 47 48 51** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 27.54 | 29.62 - 64.09 | 0.03 (!) |
| Most extreme hot/cold number, |z| | 2.17 | 1.85 - 3.57 | 0.43 |
| Numbers repeated from previous draw (avg) | 1.02 | 0.88 - 1.06 | 0.35 |
| Most frequent pair, times drawn together | 15.00 | 13.00 - 17.00 | 0.78 |
| Average sum of main numbers | 180.23 | 175.88 - 183.84 | 0.90 |
| Spread (SD) of sums | 34.84 | 33.41 - 38.73 | 0.34 |
| Average count of odd numbers | 3.40 | 3.36 - 3.64 | 0.16 |
| Share of draws with a consecutive pair | 0.59 | 0.56 - 0.67 | 0.44 |

1 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 6   55x  z=+1.71  ########################
36   53x  z=+1.38  #######################
28   52x  z=+1.22  #######################
 7   51x  z=+1.06  ######################
43   51x  z=+1.06  ######################
 4   50x  z=+0.90  ######################
22   50x  z=+0.90  ######################
32   50x  z=+0.90  ######################
```

Cold numbers (drawn less than expected):

```
17   31x  z=-2.17  ##############
42   35x  z=-1.53  ###############
27   36x  z=-1.36  ################
26   37x  z=-1.20  ################
15   39x  z=-0.88  #################
14   39x  z=-0.88  #################
13   39x  z=-0.88  #################
49   40x  z=-0.72  #################
```

Most overdue (draws since last seen): 18 (24), 14 (21), 42 (20), 38 (19), 2 (17), 12 (16), 22 (16), 41 (13)

Most frequent pairs: 22-46 (15x), 6-43 (14x), 28-32 (12x), 6-30 (12x), 5-34 (12x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 220 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.964 | 0.969 | -0.08 | 4 of 7 |
| cold | 1.059 | 0.969 | +1.57 | 4 of 7 |
| overdue | 0.986 | 0.969 | +0.31 | 3 of 7 |
| ensemble | 0.932 | 0.969 | -0.64 | 4 of 7 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Lotto 6/49

- Draws analysed: **319** (2023-11-11 to 2026-11-28), 6 main numbers from 1-49
- Jackpot odds per line: 1 in 13,983,816

### Picks for the 2026-12-02 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **09 17 18 23 28 37** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **20 32 40 42 45 48** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 35.04 | 27.41 - 60.90 | 0.36 |
| Most extreme hot/cold number, |z| | 2.21 | 1.72 - 3.43 | 0.57 |
| Numbers repeated from previous draw (avg) | 0.74 | 0.65 - 0.82 | 0.99 |
| Most frequent pair, times drawn together | 11.00 | 10.00 - 14.00 | 0.66 |
| Average sum of main numbers | 150.87 | 146.43 - 153.55 | 0.64 |
| Spread (SD) of sums | 31.87 | 30.33 - 35.14 | 0.49 |
| Average count of odd numbers | 3.13 | 2.94 - 3.18 | 0.34 |
| Share of draws with a consecutive pair | 0.50 | 0.44 - 0.55 | 1.00 |

0 of 8 statistics fall outside the fair-draw range at p<0.05 (about 0.4 expected by chance alone).

Hot numbers (drawn more than expected):

```
 9   52x  z=+2.21  ########################
39   52x  z=+2.21  ########################
42   48x  z=+1.53  ######################
28   46x  z=+1.19  #####################
46   46x  z=+1.19  #####################
49   46x  z=+1.19  #####################
37   45x  z=+1.01  #####################
41   45x  z=+1.01  #####################
```

Cold numbers (drawn less than expected):

```
47   28x  z=-1.89  #############
24   29x  z=-1.72  #############
31   30x  z=-1.55  ##############
19   30x  z=-1.55  ##############
43   31x  z=-1.38  ##############
 6   33x  z=-1.04  ###############
32   34x  z=-0.86  ################
12   34x  z=-0.86  ################
```

Most overdue (draws since last seen): 6 (25), 14 (23), 17 (22), 48 (21), 13 (20), 32 (19), 35 (19), 7 (16)

Most frequent pairs: 18-39 (11x), 46-49 (10x), 39-41 (10x), 28-42 (10x), 26-35 (10x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 219 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.767 | 0.735 | +0.63 | 3 of 6 |
| cold | 0.763 | 0.735 | +0.54 | 3 of 6 |
| overdue | 0.726 | 0.735 | -0.17 | 3 of 6 |
| ensemble | 0.758 | 0.735 | +0.45 | 3 of 6 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

## Daily Grand

- Draws analysed: **322** (2023-11-02 to 2026-11-30), 5 main numbers from 1-49
- Jackpot odds per line: 1 in 13,348,188

### Picks for the 2026-12-03 draw

| Set | Numbers | Basis |
|---|---|---|
| A - pattern | **06 25 36 37 42 + Grand Number 6** | top ensemble score (long-run + recent frequency, overdue) with a typical sum/odd-even shape |
| B - anti-crowd | **20 40 41 43 49 + Grand Number 1** | numbers human players under-pick; no overlap with A |

### 1. Observe - is anything non-random?

| Statistic | Observed | Fair-draw 95% range | p |
|---|---|---|---|
| Frequency chi-square (are some numbers favoured?) | 50.77 | 28.36 - 63.12 | 0.43 |
| Most extreme hot/cold number, |z| | 2.97 | 1.81 - 3.52 | 0.33 |
| Numbers repeated from previous draw (avg) | 0.46 | 0.44 - 0.58 | 0.22 |
| Most frequent pair, times drawn together | 9.00 | 8.00 - 12.00 | 1.00 |
| Average sum of main numbers | 127.86 | 121.66 - 128.28 | 0.08 |
| Spread (SD) of sums | 29.95 | 28.08 - 32.44 | 0.82 |
| Average count of odd numbers | 2.60 | 2.44 - 2.67 | 0.41 |
| Share of draws with a consecutive pair | 0.33 | 0.31 - 0.41 | 0.27 |
| Grand Number frequency chi-square | 8.65 | 1.30 - 14.35 | 0.39 |

0 of 9 statistics fall outside the fair-draw range at p<0.05 (about 0.5 expected by chance alone).

Hot numbers (drawn more than expected):

```
42   49x  z=+2.97  ########################
37   48x  z=+2.79  ########################
 5   40x  z=+1.32  ####################
25   40x  z=+1.32  ####################
18   39x  z=+1.13  ###################
33   39x  z=+1.13  ###################
36   39x  z=+1.13  ###################
45   39x  z=+1.13  ###################
```

Cold numbers (drawn less than expected):

```
40   20x  z=-2.37  ##########
15   23x  z=-1.81  ###########
 4   23x  z=-1.81  ###########
38   24x  z=-1.63  ############
 9   24x  z=-1.63  ############
26   25x  z=-1.45  ############
16   25x  z=-1.45  ############
34   26x  z=-1.26  #############
```

Most overdue (draws since last seen): 11 (34), 4 (32), 15 (30), 49 (29), 23 (26), 31 (23), 19 (22), 6 (19)

Most frequent pairs: 37-42 (9x), 28-42 (9x), 25-42 (9x), 21-37 (9x), 35-45 (8x)

### 2. Learn - does any strategy beat random?

Walk-forward over the last 222 draws; each pick uses only earlier draws.

| Strategy | Avg matches/ticket | Random expectation | z | Best single ticket |
|---|---|---|---|---|
| hot | 0.554 | 0.510 | +1.01 | 2 of 5 |
| cold | 0.486 | 0.510 | -0.55 | 2 of 5 |
| overdue | 0.545 | 0.510 | +0.80 | 2 of 5 |
| ensemble | 0.554 | 0.510 | +1.01 | 2 of 5 |

No strategy differs from random by more than noise (|z| < 2.5 for all).

