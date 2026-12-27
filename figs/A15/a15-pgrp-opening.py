"""A15, Chapter 2, fig:pgrp-opening. The number of groups of each order up to 1000, on a logarithmic scale.

COUNTS holds the numbers of groups of the orders 1 to 1000, copied from the table of the sequence A000001 of the OEIS. The program
checks the sums that the text uses."""

import math

from mhb.figlib import FULL, figure

COUNTS = """
1 1 1 2 1 2 1 5 2 2 1 5 1 2 1 14 1 5 1 5 2 2 1 15 2 2 5 4 1 4 1 51 1 2 1 14 1 2 2 14 1 6 1 4 2 2 1 52 2 5 1 5 1 15 2
13 2 2 1 13 1 2 4 267 1 4 1 5 1 4 1 50 1 2 3 4 1 6 1 52 15 2 1 15 1 2 1 12 1 10 1 4 2 2 1 231 1 5 2 16 1 4 1 14 2 2 1
45 1 6 2 43 1 6 1 5 4 2 1 47 2 2 1 4 5 16 1 2328 2 4 1 10 1 2 5 15 1 4 1 11 1 2 1 197 1 2 6 5 1 13 1 12 2 4 2 18 1 2 1
238 1 55 1 5 2 2 1 57 2 4 5 4 1 4 2 42 1 2 1 37 1 4 2 12 1 6 1 4 13 4 1 1543 1 2 2 12 1 10 1 52 2 2 2 12 2 2 2 51 1 12
1 5 1 2 1 177 1 2 2 15 1 6 1 197 6 2 1 15 1 4 2 14 1 16 1 4 2 4 1 208 1 5 67 5 2 4 1 12 1 15 1 46 2 2 1 56092 1 6 1 15
2 2 1 39 1 4 1 4 1 30 1 54 5 2 4 10 1 2 4 40 1 4 1 4 2 4 1 1045 2 4 2 5 1 23 1 14 5 2 1 49 2 2 1 42 2 10 1 9 2 6 1 61
1 2 4 4 1 4 1 1640 1 4 1 176 2 2 2 15 1 12 1 4 5 2 1 228 1 5 1 15 1 18 5 12 1 2 1 12 1 10 14 195 1 4 2 5 2 2 1 162 2 2
3 11 1 6 1 42 2 4 1 15 1 4 7 12 1 60 1 11 2 2 1 20169 2 2 4 5 1 12 1 44 1 2 1 30 1 2 5 221 1 6 1 5 16 6 1 46 1 6 1 4 1
10 1 235 2 4 1 41 1 2 2 14 2 4 1 4 2 4 1 775 1 4 1 5 1 6 1 51 13 4 1 18 1 2 1 1396 1 34 1 5 2 2 1 54 1 2 5 11 1 12 1
51 4 2 1 55 1 4 2 12 1 6 2 11 2 2 1 1213 1 2 2 12 1 261 1 14 2 10 1 12 1 4 4 42 2 4 1 56 1 2 1 202 2 6 6 4 1 8 1
10494213 15 2 1 15 1 4 1 49 1 10 1 4 6 2 1 170 2 4 2 9 1 4 1 12 1 2 2 119 1 2 2 246 1 24 1 5 4 16 1 39 1 2 2 4 1 16 1
180 1 2 1 10 1 2 49 12 1 12 1 11 1 4 2 8681 1 5 2 15 1 6 1 15 4 2 1 66 1 4 1 51 1 30 1 5 2 4 1 205 1 6 4 4 7 4 1 195 3
6 1 36 1 2 2 35 1 6 1 15 5 2 1 260 15 2 2 5 1 32 1 12 2 2 1 12 2 4 2 21541 1 4 1 9 2 4 1 757 1 10 5 4 1 6 2 53 5 4 1
40 1 2 2 12 1 18 1 4 2 4 1 1280 1 2 17 16 1 4 1 53 1 4 1 51 1 15 2 42 2 8 1 5 4 2 1 44 1 2 1 36 1 62 1 1387 1 2 1 10 1
6 4 15 1 12 2 4 1 2 1 840 1 5 2 5 2 13 1 40 504 4 1 18 1 2 6 195 2 10 1 15 5 4 1 54 1 2 2 11 1 39 1 42 1 4 2 189 1 2 2
39 1 6 1 4 2 2 1 1090235 1 12 1 5 1 16 4 15 5 2 1 53 1 4 5 172 1 4 1 5 1 4 2 137 1 2 1 4 1 24 1 1211 2 2 1 15 1 4 1 14
1 113 1 16 2 4 1 205 1 2 11 20 1 4 1 12 5 4 1 30 1 4 2 1630 2 6 1 9 13 2 1 186 2 2 1 4 2 10 2 51 2 10 1 10 1 4 5 12 1
12 1 11 2 2 1 4725 1 2 3 9 1 8 1 14 4 4 5 18 1 2 1 221 1 68 1 15 1 2 1 61 2 4 15 4 1 4 1 19349 2 2 1 150 1 4 7 15 2 6
1 4 2 8 1 222 1 2 4 5 1 30 1 39 2 2 1 34 2 2 4 235 1 18 2 5 1 2 2 222 1 4 2 11 1 6 1 42 13 4 1 15 1 10 1 42 1 10 2 4 1
2 1 11394 2 4 2 5 1 12 1 42 2 4 1 900 1 2 6 51 1 6 2 34 5 2 1 46 1 4 2 11 1 30 1 196 2 6 1 10 1 2 15 199
"""
N = [0, *map(int, COUNTS.split())]
assert len(N) == 1001 and sum(N) == 11758814 and N[512] == 10494213 == max(N)
assert [N[2**k] for k in range(10)] == [1, 1, 2, 5, 14, 51, 267, 2328, 56092, 10494213]
POWERS = [2**k for k in range(1, 10)]
assert sorted(range(1001), key=lambda n: -N[n])[:6] == [512, 768, 256, 640, 384, 896] and N[768] == 1090235
K = 62     # a unit of the picture is one order, and a factor of 10 is K units high

ALT = ("Bars for the orders 1 to 1000 on a logarithmic axis from 1 to 10 million. Most bars are short. The bar of order 512 is the highest, "
       "with 10494213 groups. The next ones are 768 with 1090235 groups and 256 with 56092 groups. The bars of the powers of 2 are "
       "thick, and the orders 32, 64, 128, 256 and 512 stand above theirs.")


@figure("a15-pgrp-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    c.axes(0, 1000, 0, 7 * K, xlabel="n", ylabel=r"\text{groups}", xticks=[200, 400, 600, 800, 1000],
           yticks=[K * k for k in range(1, 8)], yticklabels=["10"] + [f"10^{k}" for k in range(2, 8)], grid=True, over=25)
    for n in range(1, 1001):
        if N[n] > 1 and n not in POWERS:
            c.segment((n, 0), (n, K * math.log10(N[n])), color="muted", width=0.3)
    for n in POWERS:
        if N[n] > 1:
            c.segment((n, 0), (n, K * math.log10(N[n])), color="accent", width=1.8)
        if n >= 32:
            c.label((n, K * math.log10(N[n])), str(n), pos="above", color="accent", size="scriptsize", gap=1.5)
