"""A3, Chapter 9, fig:jh-factor-bars. The composition factors of some small groups, as stacked bars.

Each bar is one group. Its segments are the composition factors from the top of a composition series down, and the
height of a segment is the base-2 logarithm of the order of the factor, so the height of a bar is log_2 |G|. S_4 and
Z/24 have the same factors, and so have Q_8, D_4 and Z/8: the factors do not determine the group. The program checks
that the factor orders multiply to the order of each group.
"""

from math import log2, prod

from mhb.figlib import FULL, figure

GROUPS = [
    (r"S_4", 24, [2, 3, 2, 2]),
    (r"\mathbb{Z}/24", 24, [2, 2, 2, 3]),
    (r"D_6", 12, [2, 2, 3]),
    (r"Q_8", 8, [2, 2, 2]),
    (r"D_4", 8, [2, 2, 2]),
    (r"\mathbb{Z}/8", 8, [2, 2, 2]),
    (r"A_5", 60, [60]),
    (r"S_5", 120, [2, 60]),
]
assert all(prod(f) == n for _, n, f in GROUPS)
COL = {2: "series1", 3: "series2", 60: "series3"}
NAME = {2: r"\mathbb{Z}/2", 3: r"\mathbb{Z}/3", 60: r"A_5"}

ALT = ("Eight stacked bars, one for each of S_4, Z/24, D_6, Q_8, D_4, Z/8, A_5 and S_5. Each bar is cut into its "
       "composition factors, with heights proportional to the logarithms of their orders. S_4 and Z/24 both have "
       "three factors Z/2 and one Z/3. D_6 has two Z/2 and one Z/3. Q_8, D_4 and Z/8 have three Z/2. A_5 is one "
       "block, and S_5 is a block A_5 under a Z/2.")

SY, BW, GAP = 0.3, 0.5, 0.82


@figure("a3-jh-factor-bars", size=(FULL, 2.6), alt=ALT)
def bars(c):
    for i, (g, n, f) in enumerate(GROUPS):
        x = GAP * i
        y = SY * log2(n)
        for p in f:
            h = SY * log2(p)
            c.region([(x, y), (x + BW, y), (x + BW, y - h), (x, y - h)], color=COL[p], k=0.72, edge="ink",
                     width=0.5)
            c.label((x + BW / 2, y - h / 2), NAME[p], pos="center", size="tiny")
            y -= h
        c.label((x + BW / 2, 0), g, pos="below", size="footnotesize")
        c.label((x + BW / 2, SY * log2(n)), str(n), pos="above", size="scriptsize", color="muted")
    c.segment((-0.1, 0), (GAP * (len(GROUPS) - 1) + BW + 0.1, 0), color="ink", width=0.5)
