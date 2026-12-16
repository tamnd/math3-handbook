"""G1, Chapter 10, fig:metz-refinement. An open cover of R that is not locally finite, and a locally finite refinement.

Panel (a): the intervals (-n, n) for n = 1, ..., 5, one above the other, with hollow ends; a point x = 0.5 lies in
all of them. Panel (b): the intervals (n - 1, n + 1) for n = -4, ..., 4 on two alternating rows. The program checks
that each interval of (b) lies in some interval of (a) when n is allowed up to 5, and that a neighbourhood
(x - 1/2, x + 1/2) meets at most three intervals of (b).
"""

from mhb.figlib import FULL, figure

X = 0.5
COVER = [(-n, n) for n in range(1, 6)]
REFINE = [(n - 1, n + 1) for n in range(-4, 5)]
assert all(any(a <= lo and hi <= b for a, b in COVER) for lo, hi in REFINE)
assert all(lo < X < hi for lo, hi in COVER)
assert sum(lo < X + 0.5 and hi > X - 0.5 for lo, hi in REFINE) <= 3
ALT = ("Two panels. Left: five open intervals centred at 0, of half-lengths 1 to 5, stacked above a number line, "
       "with a point x inside all of them. Right: nine open intervals of length 2 centred at the integers from -4 "
       "to 4, on two alternating rows above a number line.")


def interval(c, lo, hi, y, color):
    c.segment((lo, y), (hi, y), color=color, width=1.1)
    c.point((lo, y), r=1.1, color=color, hollow=True)
    c.point((hi, y), r=1.1, color=color, hollow=True)


@figure("g1-metz-refinement", size=(FULL, 1.6), panels=2, aspect="auto", alt=ALT)
def refinement(a, b):
    for c in (a, b):
        c.segment((-5.4, 0), (5.4, 0), color="ink", width=0.6)
        for v in (-4, -2, 0, 2, 4):
            c.label((v, 0), str(v), pos="below", size="scriptsize")
        c.view(-5.6, 5.6, -0.45, 1.6)
    for k, (lo, hi) in enumerate(COVER):
        interval(a, lo, hi, 0.25 + 0.25 * k, "accent")
    a.point((X, 0), r=1.3)
    a.segment((X, 0), (X, 1.4), color="muted", width=0.5, dash="dashed")
    a.label((X, 1.4), "x", pos="above", size="scriptsize")
    for k, (lo, hi) in enumerate(REFINE):
        interval(b, lo, hi, 0.3 + 0.3 * (k % 2), "accent")
