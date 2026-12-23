"""N20, Chapter 4, fig:rcfb-tangent. A curve and small segments in three discs around a point, each enlarged to one size.

The curve is y = 0.7 x^2 - 0.35 x^3 with the tangent line y = 0 at x = 0. At the distance s from 0 the added segments have lengths
of the size s^1.9. The program computes the length of both parts in each disc and checks that the share of the segments falls.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RADII = (1.0, 0.25, 0.0625)
rng = np.random.default_rng(4)
SEG = []
for k in range(5):
    outer = 1.1 * 4.0 ** -k
    for _ in range(26):
        s = outer * math.sqrt(rng.uniform(1 / 16, 1))
        a, b = rng.uniform(0, 2 * math.pi), rng.uniform(0, math.pi)
        h = 0.14 * s ** 1.9
        c = np.array([s * math.cos(a), s * math.sin(a)])
        d = h * np.array([math.cos(b), math.sin(b)])
        SEG.append((c - d, c + d))


def curve(x):
    return 0.7 * x * x - 0.35 * x ** 3


def cut(p, q, r):
    """The part of the segment pq in the disc of radius r around 0, or None."""
    d = q - p
    a, b, c = d @ d, 2 * p @ d, p @ p - r * r
    disc = b * b - 4 * a * c
    if disc <= 0:
        return None
    u, v = (-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)
    u, v = max(u, 0), min(v, 1)
    return (p + u * d, p + v * d) if u < v else None


def arc(r):
    x = np.linspace(-r, r, 4001)
    keep = x * x + curve(x) ** 2 <= r * r
    return np.stack([x[keep], curve(x[keep])], axis=1)


SHARES = []
for r in RADII:
    small = sum(np.linalg.norm(c[1] - c[0]) for p, q in SEG if (c := cut(p, q, r)))
    main = np.linalg.norm(np.diff(arc(r), axis=0), axis=1).sum()
    SHARES.append(small / (small + main))
    assert 1.95 * r < main < 2.2 * r
print(SHARES)
assert SHARES[0] > 1.5 * SHARES[1] > 4 * SHARES[2] > 0
assert max(abs(arc(r)[:, 1]).max() / r for r in RADII[1:]) < 0.2
ALT = ("Three discs of the same size with the same center x. In (a) a curve bends upward on both sides of x and many small "
       "segments lie around it. In (b) the curve is nearly straight and the segments are shorter. In (c) the curve looks like "
       "a straight line, and the segments are tiny.")


@figure("n20-rcfb-tangent", size=(FULL * 0.95, 1.95), panels=3, share=True, alt=ALT)
def draw(*cs):
    for c, r, name in zip(cs, RADII, ("r", r"r/4", r"r/16")):
        c.circle((0, 0), 1, color="muted", width=0.7)
        c.segment((-1, 0), (1, 0), color="muted", width=0.5, dash="dashed")
        for p, q in SEG:
            if s := cut(p, q, r):
                c.segment(s[0] / r, s[1] / r, color="ink", width=0.7)
        c.path(arc(r)[::40] / r, color="accent", width=1.4)
        c.point((0, 0), r=2.0)
        c.label((math.cos(-0.9), math.sin(-0.9)), name, pos="below right", gap=2)
