"""N20, Chapter 1, fig:hcov-density. A curve of two segments, and the quotients H^1(E n B(x, r)) / (2r) at three points.

E consists of the segment from (0, 0) to (2, 0) and the segment from (2, 0) to (2, 1). The program checks the formulas
for the length of E in a ball against a sum over many short pieces.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = (0, 0), (1, 0), (2, 0)


def segment(t):
    """The length of the part of [0, 1] with sqrt(1 + y^2) or sqrt(4 + y^2) below r, from t = r^2 - 1 or r^2 - 4."""
    return min(1.0, math.sqrt(t)) if t > 0 else 0.0


def length(p, r):
    if p == A:
        return min(r, 2) + segment(r * r - 4)
    if p == B:
        return 2 * min(r, 1) + segment(r * r - 1)
    return min(r, 2) + min(r, 1)


def quotient(p, r):
    return length(p, r) / (2 * r)


N = 20000
MID = (np.arange(N) + 0.5) / N
PIECES = [(2 * MID, 0 * MID, 2 / N), (2 + 0 * MID, MID, 1 / N)]
for P in (A, B, C):
    for r in (0.3, 0.9, 1.2, 1.7, 2.1, 2.5):
        total = sum(w * np.count_nonzero((x - P[0]) ** 2 + (y - P[1]) ** 2 <= r * r) for x, y, w in PIECES)
        assert math.isclose(total, length(P, r), abs_tol=5e-4)
assert all(math.isclose(quotient(P, 1e-3), v) for P, v in ((A, 0.5), (B, 1), (C, 1)))
assert all(math.isclose(quotient(P, 2.5), 3 / 5) for P in (A, B, C))

ALT = ("(a) A horizontal segment with a shorter vertical segment at its right end. The left end is marked a, the "
       "middle b and the corner c, each with a small circle around it. (b) Three curves over r from 0 to 3. The curve "
       "of a begins at one half. The curves of b and c begin at 1, and after r = 1 the one of b rises a little and the "
       "one of c falls. For large r all three fall together.")


@figure("n20-hcov-density", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=[1, 1.35], alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.path([(0, 0), (2, 0), (2, 1)], color="ink", width=1.3)
    for k, (p, name, pos) in enumerate(((A, "a", "below"), (B, "b", "below"), (C, "c", "below"))):
        one.circle(p, 0.33, color="muted", width=0.5, dash="dashed")
        one.point(p, color=f"series{k + 1}", r=2.2)
        one.label((p[0], -0.33), name, pos=pos, color=f"series{k + 1}")
    two.axes(0, 3, 0, 1.15, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.08)
    grid = sorted(set(np.linspace(0.001, 3, 241)) | {1.0, math.sqrt(2), 2.0, math.sqrt(5)}
                  | {1 + 0.0005 * k * k for k in range(1, 12)} | {2 + 0.0005 * k * k for k in range(1, 12)})
    for k, (p, dash) in enumerate(((A, "solid"), (B, "solid"), (C, "dashed"))):
        two.path([(r, quotient(p, r)) for r in grid], color=f"series{k + 1}", width=1.2, dash=dash)
    two.label((1.0, 0.5), "a", pos="below", color="series1")
    two.label((1.45, quotient(B, 1.45)), "b", pos="above", color="series2")
    two.label((1.5, quotient(C, 1.5)), "c", pos="below", color="series3", gap=4)
