"""A10, Chapter 5, fig:exto-cubic. The degrees in the resolution of the twisted cubic, and the count in each degree.

S = k[x, y, z, w] has the dimension C(j + 3, 3) in degree j. The program checks the alternating sum against 3j + 1 up
to degree 60.
"""

from math import comb

from mhb.figlib import FULL, figure

BETTI = {(0, 0): 1, (1, 2): 3, (2, 3): 2}


def dim(j):
    return comb(j + 3, 3) if j >= 0 else 0


def terms(j):
    return [sum(b * dim(j - a) for (i, a), b in BETTI.items() if i == k) for k in range(3)]


for j in range(61):
    a = terms(j)
    assert a[0] - a[1] + a[2] == 3 * j + 1

ALT = ("Five rows for the degrees 0 to 4. The left part has three columns with dots: one dot for S in degree 0, "
       "three dots for S(-2) in degree 2, and two dots for S(-3) in degree 3. The right part has the dimensions: 1, "
       "4, 10, 20, 35 for S, then 0, 0, 3, 12, 30, then 0, 0, 0, 2, 8, and in color the results 1, 4, 7, 10, 13.")
H, COL = 0.5, {2: 0.9, 1: 2.4, 0: 3.7}


@figure("a10-exto-cubic", size=(FULL, 2.5), alt=ALT)
def cubic(c):
    top = 5 * H + 0.1
    for i, t in ((2, "S(-3)^2"), (1, "S(-2)^3"), (0, "S")):
        c.label((COL[i], top), t, pos="center", size="small")
    c.arrow((1.45, top), (1.85, top), width=0.7)
    c.arrow((2.95, top), (3.45, top), width=0.7)
    for x, t in ((5.4, "S"), (6.5, "S(-2)^3"), (7.75, "S(-3)^2"), (8.9, "S/I")):
        c.label((x, top), t, pos="center", size="small", color="accent" if "I" in t else "ink")
    c.label((-0.35, top), "j", pos="center", size="small", color="muted")
    for j in range(5):
        y = j * H
        c.segment((0.1, y), (4.2, y), color="light", width=0.6)
        c.label((-0.35, y), str(j), pos="center", size="small", color="muted")
        a = terms(j)
        total = a[0] - a[1] + a[2]
        for x, t in ((5.4, a[0]), (5.95, "-"), (6.5, a[1]), (7.12, "+"), (7.75, a[2]), (8.32, "="), (8.9, total)):
            c.label((x, y), str(t), pos="center", size="small", color="accent" if x == 8.9 else "ink")
    for (i, a), b in BETTI.items():
        for n in range(b):
            c.point((COL[i] + 0.2 * (n - (b - 1) / 2), a * H), r=2.4, color="accent")
