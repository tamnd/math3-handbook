"""G5, Chapter 8, fig:cell-rpn-boundary. The cellular boundary of RP^n through two hemispheres.

(a) k = 2. On the left the circle S^1 = boundary of the 2-cell, split at (+-1, 0) into the upper half (solid) and the
lower half (dashed), each with a counterclockwise arrow. The quotient map q sends both halves once round the circle
RP^1 on the right in the same direction, so the coefficient is 1 + 1 = 2. (b) k = 3. On the left the sphere S^2 with
its equator, the upper hemisphere D_+ marked +1 and the lower hemisphere D_- marked -1; on the right the 2-cell of
RP^2 as a disc. The program checks d_k = 1 + deg(antipodal map of S^(k-1)) = 1 + (-1)^k for k = 2, 3, with the degree
of the antipodal map of S^(k-1) found as det(-I_k).
"""

import numpy as np

from mhb.figlib import FULL, figure


def d(k):
    return 1 + round(np.linalg.det(-np.eye(k)))


assert d(2) == 2 and d(3) == 0
# the antipodal map of S^1 is the rotation by pi: it sends the upper half onto the lower one with the same direction
up = np.array([[np.cos(t), np.sin(t)] for t in np.linspace(0, np.pi, 9)])
assert np.allclose(-up[0], [-1, 0]) and np.allclose(-up[-1], [1, 0]) and (-up[1:-1, 1] < 0).all()

ALT = ("Two pictures. Left: a circle whose upper half is solid and lower half dashed, both with counterclockwise "
       "arrows, mapped by q to a second circle labelled R P one with one counterclockwise arrow, and the formula d "
       "two equals one plus one equals two. Right: a sphere cut by its equator into an upper hemisphere marked plus "
       "one and a lower hemisphere marked minus one, both mapped by q onto a disc labelled e two, with the formula d "
       "three equals one minus one equals zero.")


def ell(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 120))
    pts = np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)
    c.path(pts, **kw)
    return pts


@figure("g5-cell-rpn-boundary", size=(FULL * 0.95, 1.75), panels=2, alt=ALT)
def plot(a, b):
    top = ell(a, 0, 0, 0.8, 0.8, 0, 180, color="accent", width=1.3)
    bot = ell(a, 0, 0, 0.8, 0.8, 180, 360, color="accent", width=1.3, dash="dashed")
    a.arrow(top[58], top[62], color="accent", width=1.3)
    a.arrow(bot[58], bot[62], color="accent", width=1.3)
    a.point((0.8, 0), r=2.0)
    a.point((-0.8, 0), r=2.0)
    a.label((0, 0.8), "+1", pos="above", size="footnotesize")
    a.label((0, -0.8), "+1", pos="below", size="footnotesize")
    a.label((0, 0), "S^1", pos="center", size="footnotesize")
    a.arrow((1.0, 0), (1.6, 0), label="q", pos="above")
    rp = ell(a, 2.4, 0, 0.55, 0.55, 0, 360, color="ink", width=1.0)
    a.arrow(rp[28], rp[32], color="ink", width=1.0)
    a.point((2.95, 0), r=2.0)
    a.label((2.4, 0), r"\mathbb{R}P^1", pos="center", size="footnotesize")
    a.label((1.2, -1.15), "d_2 = 1 + 1 = 2", pos="center", size="footnotesize")
    a.view(-1.0, 3.2, -1.35, 1.1)

    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    b.region(np.stack([0.8 * np.cos(t), 0.8 * np.sin(t)], axis=1), color="accent", k=0.9)
    b.circle((0, 0), 0.8, color="ink", width=0.8)
    ell(b, 0, 0, 0.8, 0.24, 180, 360, color="ink", width=0.8)
    ell(b, 0, 0, 0.8, 0.24, 0, 180, color="ink", width=0.6, dash="dashed")
    b.label((0, 0.45), "D_+", pos="center", size="footnotesize")
    b.label((0, -0.5), "D_-", pos="center", size="footnotesize")
    b.label((0, 0.8), "+1", pos="above", size="footnotesize")
    b.label((0, -0.8), "-1", pos="below", size="footnotesize")
    b.arrow((1.0, 0), (1.6, 0), label="q", pos="above")
    b.region(np.stack([2.4 + 0.55 * np.cos(t), 0.55 * np.sin(t)], axis=1), color="accent", k=0.75)
    b.circle((2.4, 0), 0.55, color="ink", width=0.8)
    b.label((2.4, 0), "e^2", pos="center", size="footnotesize")
    b.label((1.2, -1.15), "d_3 = 1 - 1 = 0", pos="center", size="footnotesize")
    b.view(-1.0, 3.2, -1.35, 1.1)
