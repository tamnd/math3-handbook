"""N6, Chapter 2, fig:salg-uniqueness. Half-lines fix a measure on the line.

Left: the half-lines (-inf, x] for three values of x. They form a pi-system, since the intersection of two
half-lines is a half-line. Right: the function F(x) = mu((-inf, x]) of a probability with a jump of 0.2 at x = 0.5
and a smooth part, and the measure mu((a, b]] = F(b) - F(a) of an interval as the rise of F from a to b. Two
measures with the same F agree on the half-lines, so on all intervals (a, b], and by the uniqueness theorem on all
Borel sets.

The program checks that F increases from 0 to 1, is right-continuous at the jump, and computes F(b) - F(a).
"""

import math

from mhb.figlib import FULL, figure


def F(x):
    smooth = 0.8 / (1 + math.exp(-2.2 * x))
    return smooth + (0.2 if x >= 0.5 else 0.0)


XS = [-3 + 6 * k / 600 for k in range(601)]
assert all(F(u) <= F(v) for u, v in zip(XS, XS[1:]))
assert F(-30) < 1e-9 and abs(F(30) - 1) < 1e-9 and F(0.5) - F(0.5 - 1e-9) > 0.19
A_, B_ = -0.8, 1.2
RISE = F(B_) - F(A_)
assert 0.75 < RISE < 0.9
ALT = ("(a) Three arrows pointing left from dots x1, x2, x3, each longer than the one above. (b) The graph of F: it "
       "rises smoothly from 0, jumps from an open circle to a filled dot just right of the vertical axis, then "
       "levels off near 1. A brace between its heights at a and b reads mu((a, b]) = F(b) minus F(a).")


OPTS = dict(size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(0.8, 1.2), alt=ALT)


@figure("n6-salg-uniqueness", **OPTS)
def uniqueness(a, b):
    for i, x in enumerate([-0.6, 0.4, 1.3]):
        y = 0.35 * (2 - i)
        a.arrow((x, y), (-2.0, y), color="accent", width=1.4)
        a.point((x, y), color="accent", r=1.8)
        a.label((x, y), r"x_%d" % (i + 1), pos="right", size="footnotesize")
    a.segment((-2.0, -0.3), (2.0, -0.3), color="muted", width=0.4)
    a.caption = r"half-lines $(-\infty, x]$"
    b.axes(-3, 3, 0, 1.05, xlabel="x", ylabel="", xticks=(), yticks=[1], yticklabels=["1"])
    b.function(F, -3, 0.5 - 1e-6, n=200, color="accent")
    b.function(F, 0.5, 3, n=200, color="accent")
    b.point((0.5, F(0.5 - 1e-9)), color="accent", hollow=True)
    b.point((0.5, F(0.5)), color="accent")
    for x, t in [(A_, "a"), (B_, "b")]:
        b.helper((x, 0), (x, F(x)))
        b.label((x, 0), t, pos="below", size="footnotesize")
        b.helper((x, F(x)), (3.1, F(x)))
    b.brace((3.2, F(B_)), (3.2, F(A_)), r"\mu((a, b]) = F(b) - F(a)", size="footnotesize")
    b.caption = r"$F(x) = \mu((-\infty, x])$"
