"""G1, Chapter 10, fig:metz-locally-finite. A locally finite family and a family that is not locally finite.

Panel (a): the intervals [n, n + 2] for n = -3, ..., 3 on three rows above the real line, a point x = 0.6
and its neighbourhood (x - 1, x + 1), shaded. The intervals that meet the neighbourhood are drawn in the accent
colour; the program checks that there are four of them. Panel (b): the intervals [1/(n+1), 1/n] for n = 1, ..., 14
in [0, 1] on alternating rows, with a shaded neighbourhood [0, 0.12) of 0 that meets infinitely many of them; the
program checks that each drawn interval with n >= 8 meets it.
"""

from mhb.figlib import FULL, figure

X = 0.6
NB = (X - 1, X + 1)
A = [(n, n + 2) for n in range(-3, 4)]
MEETS = [lo < NB[1] and hi > NB[0] for lo, hi in A]
assert sum(MEETS) == 4
B = [(1 / (n + 1), 1 / n) for n in range(1, 15)]
EPS = 0.12
assert all(lo < EPS for n, (lo, hi) in enumerate(B, start=1) if n >= 8)
ALT = ("Two panels. Left: a number line with seven overlapping closed intervals of length 2 on three rows, and a "
       "shaded neighbourhood of a point x; four intervals that meet it are coloured. Right: the unit interval with "
       "closed intervals from 1 over n plus 1 to 1 over n on two rows, crowding toward 0, and a shaded "
       "neighbourhood of 0 that meets infinitely many of them.")


def rows(c, ivs, colours, h, y0, m):
    for k, ((lo, hi), col) in enumerate(zip(ivs, colours)):
        y = y0 + h * (k % m)
        c.segment((lo, y), (hi, y), color=col, width=1.1)
        c.point((lo, y), r=1.0, color=col)
        c.point((hi, y), r=1.0, color=col)


@figure("g1-metz-locally-finite", size=(FULL, 1.6), panels=2, aspect="auto", share=False, ratios=(1.3, 1), alt=ALT)
def lf(a, b):
    a.region([(NB[0], -0.1), (NB[1], -0.1), (NB[1], 1.0), (NB[0], 1.0)], color="accent", k=0.85)
    a.segment((-3.5, 0), (5.5, 0), color="ink", width=0.6)
    rows(a, A, ["accent" if m else "muted" for m in MEETS], 0.25, 0.25, 3)
    a.point((X, 0), r=1.3)
    a.label((X, 0), "x", pos="below", size="scriptsize")
    for n in (-2, 0, 2, 4):
        a.label((n, 0), str(n), pos="below", size="scriptsize")
    a.view(-3.6, 5.6, -0.45, 1.05)
    b.region([(0, -0.1), (EPS, -0.1), (EPS, 1.0), (0, 1.0)], color="accent", k=0.85)
    b.segment((-0.05, 0), (1.05, 0), color="ink", width=0.6)
    rows(b, B, ["accent"] * len(B), 0.35, 0.3, 2)
    for v, s in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
        b.label((v, 0), s, pos="below", size="scriptsize")
    b.view(-0.08, 1.08, -0.45, 1.05)
