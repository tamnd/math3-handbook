"""G6, Chapter 6, fig:rroc-clifford. The pairs (deg D, l(D)) that the theorems allow for g = 4.

For d = -1 to 8 the program lists all l >= 0 such that l2 = l - (d + 1 - g), the value of l(K - D), is at least 0, with
l = 0 for d < 0, l2 = 0 for d > 2g - 2, l = 1 for d = 0 only if D ~ 0 (then l2 = g), and the same for K - D. If both are
positive, Clifford's bound 2(l - 1) <= d must hold. Filled dots have l >= 1 and l2 >= 1.
"""

from mhb.figlib import FULL, figure

G = 4
DS = range(0, 9)
FILLED, HOLLOW = [], []
for d in DS:
    for l in range(0, d + 2):
        m = l - (d + 1 - G)
        if m < 0 or (d > 2 * G - 2 and m > 0):
            continue
        if l > 0 and m > 0:
            if 2 * (l - 1) <= d:
                assert 2 * (m - 1) <= 2 * G - 2 - d       # the bound for K - D is the same
                FILLED.append((d, l))
        else:
            HOLLOW.append((d, l))
assert FILLED == [(0, 1), (1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (4, 2), (4, 3), (5, 3), (6, 4)]
assert HOLLOW == [(0, 0), (1, 0), (2, 0), (3, 0), (4, 1), (5, 2), (6, 3), (7, 4), (8, 5)]

ALT = ("Dots over the degrees 0 to 8. An upper solid line goes from height 1 at degree 0 to height 4 at degree 6. A "
       "lower dashed line goes from height 0 at degree 3 to height 5 at degree 8. Ten filled dots lie on or between "
       "the two lines or at height 1. Nine hollow dots lie at height 0 for the degrees 0 to 3 and on the dashed line.")


@figure("g6-rroc-clifford", size=(FULL * 0.8, 2.3), alt=ALT)
def plot(c):
    c.axes(0, 8, 0, 5, xlabel=r"\deg D", ylabel="l(D)", xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4, 5], over=0.45, zero="")
    c.segment((3, 0), (8, 5), color="muted", width=0.9, dash="dashed")
    c.segment((0, 1), (6, 4), color="accent", width=1.0)
    for p in FILLED:
        c.point(p, r=2.4, color="accent")
    for p in HOLLOW:
        c.point(p, r=2.4, hollow=True)
