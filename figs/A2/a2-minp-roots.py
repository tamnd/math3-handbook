"""A2, Chapter 5, fig:minp-roots. Same characteristic polynomial, different minimal polynomials.

Both I and the shear S = [[1, 1], [0, 1]] have chi = (x - 1)^2. For I, m = x - 1, and each line is invariant. For S,
S - I is not 0 and (S - I)^2 = 0, so m = (x - 1)^2; S moves the point (a, b) to (a + b, b) along its horizontal
line, and the only eigenline is the horizontal axis. The method: the program checks both minimal polynomials and
that S fixes no direction off the horizontal axis.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

I2 = np.eye(2, dtype=int)
S = np.array([[1, 1], [0, 1]])
assert np.allclose(np.poly(I2), [1, -2, 1]) and np.allclose(np.poly(S), [1, -2, 1])
assert not (I2 - I2).any()                                  # m_I = x - 1
assert (S - I2).any() and not ((S - I2) @ (S - I2)).any()   # m_S = (x - 1)^2
for b in (-1, 1):
    p = np.array([0.5, b])
    q = S @ p
    assert abs(q[0] * p[1] - q[1] * p[0]) > 0.4                    # a point off the axis changes direction
GRID = [np.array([a, b]) for a in (-1, 0, 1) for b in (-1, 0, 1)]

ALT = ("Two panels. Left: a 3 by 3 grid of points that I leaves fixed, with dashed lines through the origin in "
       "several directions. Right: the same grid under the shear; the points in the top row move one step right, "
       "those in the bottom row one step left, and the middle row on the horizontal axis stays fixed.")


@figure("a2-minp-roots", size=(FULL, 2.3), panels=2, alt=ALT)
def roots(a, b):
    for c in (a, b):
        c.view(-2.3, 2.3, -1.6, 1.6)
        c.axes(-2.0, 2.0, -1.3, 1.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    for t in (0, 30, 60, 90, 120, 150):
        d = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
        a.line((0, 0), d, color="accent", dash="dashed")
    for p in GRID:
        a.point(p)
    a.caption = "$I$: $m = x - 1$"
    b.line((-1, 0), (1, 0), color="accent", width=style.VECTOR)
    for p in GRID:
        q = S @ p
        b.point(p, color="muted")
        if (q != p).any():
            b.arrow(p, q, color="accent")
            b.point(q, color="accent")
    b.caption = "$S$: $m = (x - 1)^2$"
