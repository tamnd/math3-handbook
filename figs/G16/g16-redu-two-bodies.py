"""G16, Chapter 6, fig:redu-two-bodies. Two bodies on a line with a spring, and the count of the dimensions.

The masses are 1 and 3 and V(r) = 3 r^2 / 2. The program solves the equations of the two bodies step by step and
asserts that the center moves with constant speed and that r = r(0) cos 2t, a motion with the period pi.
"""

import math

import numpy as np

from mhb.figlib import figure, style

M1, M2, V0 = 1.0, 3.0, 0.32
END = 2.2 * math.pi


def rate(x):
    q1, q2, p1, p2 = x
    f = -3 * (q1 - q2)
    return np.array([p1 / M1, p2 / M2, f, -f])


def motion(n=2200):
    h = END / n
    x = np.array([1.5, 0.0, 0.0, 0.0])
    x[1] = x[0] - 1.6
    x[2:] = M1 * V0, M2 * V0
    out = [x]
    for _ in range(n):
        a = rate(x)
        b = rate(x + h / 2 * a)
        c = rate(x + h / 2 * b)
        d = rate(x + h * c)
        x = x + h / 6 * (a + 2 * b + 2 * c + d)
        out.append(x)
    return np.linspace(0, END, n + 1), np.array(out)


T, X = motion()
CENTER = (M1 * X[:, 0] + M2 * X[:, 1]) / (M1 + M2)
assert np.allclose(CENTER, CENTER[0] + V0 * T)
assert np.allclose(X[:, 0] - X[:, 1], 1.6 * np.cos(2 * T), atol=1e-8)

ALT = ("Two panels. The left panel shows two waves over a time axis, a blue one with large swings and an orange one with "
       "small swings, around a dashed line that rises slowly. The right panel shows three boxes one below the other, with "
       "the letters Q, P, r, p, then Q, r, p, then r, p, and arrows between them with the words fix P and forget Q.")


@figure("g16-redu-two-bodies", size=(5.3, 2.3), panels=2, alt=ALT)
def draw(a, b):
    a.path([(0, -0.6), (END + 0.5, -0.6)], color="ink", width=style.VECTOR, arrow="->")
    a.path([(0, -0.6), (0, 4.0)], color="ink", width=style.VECTOR, arrow="->")
    a.label((END + 0.5, -0.6), "t", pos="below", size="footnotesize")
    a.label((0, 4.0), "q", pos="right", size="footnotesize")
    s = slice(None, None, 20)
    a.path(np.stack([T, CENTER], axis=-1)[[0, -1]], color="muted", width=style.VECTOR, dash="dashed")
    a.path(np.stack([T, X[:, 0]], axis=-1)[s], color="series1", width=1.3)
    a.path(np.stack([T, X[:, 1]], axis=-1)[s], color="series2", width=1.3)
    a.label((T[-1], X[-1, 0]), "q_1", pos="right", color="series1", size="footnotesize")
    a.label((T[-1], X[-1, 1]), "q_2", pos="right", color="series2", size="footnotesize")
    rows = ((2.0, "Q, P, r, p", "4", 1.0), (0.0, "Q, r, p", "3", 0.8), (-2.0, "r, p", "2", 0.6))
    for y, s, dim, w in rows:
        b.rounded_rect(-w, y - 0.42, w, y + 0.42, 0.12, color="series1" if dim == "2" else "ink", width=style.VECTOR)
        b.label((0, y), s, pos="center")
        b.text((-1.95, y), "dimension " + dim, size="footnotesize")
    for y, s in ((2.0, "fix $P$"), (0.0, "forget $Q$")):
        b.path([(0, y - 0.5), (0, y - 1.5)], color="ink", width=style.VECTOR, arrow="->")
        b.text((0.08, y - 1.0), s, pos="right", size="footnotesize")
    a.caption = "two bodies on a line"
    b.caption = "the count of the dimensions"
