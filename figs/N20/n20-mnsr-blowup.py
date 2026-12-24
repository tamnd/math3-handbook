"""N20, Chapter 11, fig:mnsr-blowup. A section of the surface of Scherk at one of its points, magnified by 1, 4 and 16.

The curve is y = log cos x, the section with the plane where the other variable is 0. The program computes the
oriented excess of the curve in the disc of radius 1 of each picture and checks that it falls by about the factor 16.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([0.55, math.log(math.cos(0.55))])
S = -math.tan(P[0])
FACTORS = (1, 4, 16)


def curve(k, n=8001):
    """The points of the magnified curve in the closed unit disc."""
    x = np.linspace(max(-1.5, P[0] - 1.05 / k), min(1.5, P[0] + 1.05 / k), n)
    p = k * (np.stack([x, np.log(np.cos(x))], axis=1) - P)
    return p[np.hypot(p[:, 0], p[:, 1]) <= 1]


def excess(k):
    d = np.diff(curve(k), axis=0)
    l = np.hypot(d[:, 0], d[:, 1])
    n = np.stack([-d[:, 1], d[:, 0]], axis=1) / l[:, None]
    nu = np.array([-S, 1]) / math.hypot(1, S)
    return float((((n - nu) ** 2).sum(axis=1) * l).sum())


EX = [excess(k) for k in FACTORS]
assert 12 < EX[0] / EX[1] < 20 and 15 < EX[1] / EX[2] < 17, EX
assert np.abs(curve(16) @ np.array([-S, 1])).max() < 0.06
ALT = ("Three circles of the same size with a curve through the center x. The part below the curve is shaded, and the "
       "tangent at x is dashed. In the first picture the curve bends down away from the tangent. In the second it is "
       "close to the tangent, and in the third the two lines agree for the eye.")


@figure("n20-mnsr-blowup", size=(FULL * 0.95, 1.95), panels=3, share=True, alt=ALT)
def draw(*cs):
    v = np.array([1, S]) / math.hypot(1, S)
    for c, k in zip(cs, FACTORS):
        p = curve(k)[::200]
        ends = curve(k)[[0, -1]]
        a0, a1 = (math.atan2(q[1], q[0]) for q in ends)
        while a0 > a1:
            a0 -= 2 * math.pi
        arc = [(math.cos(t), math.sin(t)) for t in np.linspace(a1, a0, 60)]
        assert min(y for _, y in arc) < -0.99
        c.region(list(p) + [ends[1]] + arc, color="accent", k=0.82)
        c.circle((0, 0), 1, color="muted", width=0.7)
        c.segment(-1.12 * v, 1.12 * v, color="ink", width=0.6, dash="dashed")
        c.path(list(p) + [ends[1]], color="accent", width=1.5)
        c.point((0, 0), "x", pos="above right", gap=3)
        c.caption = f"factor ${k}$"
