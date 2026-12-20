"""N7, Chapter 1, fig:bsp-quotient. The quotient of R^2 with the max norm by the line M = {(t, t)}.

The points of the quotient are the lines a - b = c parallel to M. The quotient norm of a line is its distance from
M, the least max norm of its points, which is |c|/2: the minimum over t of max(|a - t|, |b - t|) is reached at
t = (a + b)/2. The line a - b = 2 through (2, 0) touches the unit square only at the corner (1, -1), so its quotient
norm is 1. The program checks the formula by a search over t, and that (1, -1) is the only point of that line in the
unit square.
"""

from mhb.figlib import figure


def qnorm(a, b):
    return abs(a - b) / 2


def qsearch(a, b):
    return min(max(abs(a - t), abs(b - t)) for t in [-4 + i / 1000 for i in range(8001)])


for a, b in [(2, 0), (1, 2), (-1.5, 0.5), (0.3, 0.3), (3, -1)]:
    assert abs(qnorm(a, b) - qsearch(a, b)) < 1e-3
ON = [(t, t - 2) for t in [-3 + i / 1000 for i in range(6001)]]          # the line a - b = 2
assert [p for p in ON if max(abs(p[0]), abs(p[1])) <= 1 + 1e-12] == [(1.0, -1.0)]

W = 2.3
CS = [-2, -1, 1, 2]
NAMES = {-2: "1", -1: r"\tfrac12", 1: r"\tfrac12", 2: "1"}

ALT = ("Five parallel lines of slope 1 in the plane. The middle one, M, passes through the origin. The others are the "
       "lines a - b = c for c = -2, -1, 1 and 2, each marked with its distance 1, 1/2, 1/2 or 1 from M. The unit "
       "square of the max norm is drawn around the origin. A dot marks the point (2, 0), and its line meets the "
       "square only at the corner (1, -1).")


@figure("n7-bsp-quotient", size=(2.7, 2.7), aspect="equal", alt=ALT)
def quotient(c):
    c.view(-W, W, -W, W)
    c.line((-W, 0), (W, 0), color="light", width=0.4)
    c.line((0, -W), (0, W), color="light", width=0.4)
    c.polygon([(1, 1), (-1, 1), (-1, -1), (1, -1)], color="ink", width=0.7)
    c.line((0, 0), (1, 1), color="accent", width=1.2)
    for k in CS:
        c.line((k, 0), (k + 1, 1), color="muted", width=0.6)
        p = (-W + 0.25 + k, -W + 0.25) if k > 0 else (W - 0.25 + k, W - 0.25)
        c.label(p, NAMES[k], pos="right", size="scriptsize", color="muted", gap=3)
    c.label((1.8, 1.8), "M", pos="below right", size="footnotesize", color="accent", gap=2)
    c.point((2, 0), r=1.7)
    c.label((2, 0), "(2, 0)", pos="right", size="scriptsize", gap=2)
    c.point((1, -1), r=1.7, color="accent")
    c.label((1, -1), "(1, -1)", pos="below right", size="scriptsize", gap=2)
