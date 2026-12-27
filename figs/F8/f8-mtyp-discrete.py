"""F8 Chapter 7, fig:mtyp-discrete. The model Q x Z: copies of Z in a row, one for each rational number.

The program draws the copies for q = -1, -1/2, 0, 1/2, 1, and in each the points (q, k) with -2 <= k <= 2. It checks
that the drawing keeps the lexicographic order: the x-coordinates go up exactly when (q, k) goes up. It checks that
S(q, k) = (q, k + 1) is the next drawn point in its copy, and that between two drawn copies q < q' the copy
(q + q')/2 lies, so that no element of one copy is the successor of an element of another copy.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

COPIES = [Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1)]
KS = range(-2, 3)
GAP, STEP = 2.5, 0.33


def X(q, k):
    return float(q) * 2 * GAP + k * STEP


ELEMS = sorted((q, k) for q in COPIES for k in KS)
assert [X(*e) for e in ELEMS] == sorted(X(*e) for e in ELEMS)
assert all(X(*a) < X(*b) for a, b in zip(ELEMS, ELEMS[1:]))
for q in COPIES:
    for k in range(-2, 2):
        later = [e for e in ELEMS if e > (q, k)]
        assert later[0] == (q, k + 1)
for q, r in zip(COPIES, COPIES[1:]):
    m = (q + r) / 2
    assert q < m < r and m not in COPIES

ALT = ("Five short horizontal lines in a row, each with five dots at equal distances and dashed ends. Under them "
       "the labels q = -1, -1/2, 0, 1/2 and 1. Dots between the lines and at the two ends stand for more copies. "
       "The two ends and the middle of the middle copy are labeled (0, -2), (0, 2) and (0, 0).")


@figure("f8-mtyp-discrete", size=(FULL * 0.95, 1.3), alt=ALT)
def discrete(c):
    names = ["-1", r"-\tfrac{1}{2}", "0", r"\tfrac{1}{2}", "1"]
    for q, name in zip(COPIES, names):
        x0 = X(q, 0)
        c.segment((X(q, -2), 0), (X(q, 2), 0), color="ink", width=0.6)
        c.segment((X(q, -2) - 0.35, 0), (X(q, -2), 0), color="muted", width=0.6, dash="dashed")
        c.segment((X(q, 2), 0), (X(q, 2) + 0.35, 0), color="muted", width=0.6, dash="dashed")
        for k in KS:
            c.point((X(q, k), 0), r=1.8, color="accent" if q == 0 else "ink")
        c.label((x0, -0.12), "q = " + name, pos="below", size="footnotesize", gap=4)
    for q, r in zip([Q(-3, 2)] + COPIES, COPIES + [Q(3, 2)]):
        c.label(((X(q, 0) + X(r, 0)) / 2, 0), r"\cdots", pos="center", size="footnotesize")
    for k, name in ((-2, "(0, -2)"), (0, "(0, 0)"), (2, "(0, 2)")):
        c.label((X(0, k), 0), name, pos=90 - 10 * k, size="scriptsize", gap=5)
