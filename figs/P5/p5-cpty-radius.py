"""P5, Chapter 7, fig:cpty-radius. The rows of two channels, their center and the curve D(r || q*) = C.

A law (r_1, r_2, r_3) is a point in a triangle whose corners are the three outputs. The program finds the best input law
with the Blahut-Arimoto algorithm, checks the test of the chapter, and finds the curve by bisection on rays from q*.
Along a ray the divergence grows, since it is convex with its least value 0 in q*.
"""

import numpy as np

from mhb.figlib import FULL, figure

CORNERS = np.array([[-1, 0], [1, 0], [0, 3**0.5]])   # the outputs 1, 2, 3
LEFT = np.array([[0.7, 0.2, 0.1], [0.1, 0.8, 0.1], [0.3, 0.3, 0.4]])
RIGHT = np.array([[0.7, 0.2, 0.1], [0.1, 0.8, 0.1], [0.4, 0.5, 0.1]])


def divergence(r, q):
    on = r > 1e-15
    return float((r[on] * np.log2(r[on] / q[on])).sum())


def solve(w):
    p = np.full(3, 1 / 3)
    for _ in range(4000):
        p = p * np.exp2([divergence(row, p @ w) for row in w])
        p /= p.sum()
    q = p @ w
    d = np.array([divergence(row, q) for row in w])
    assert np.isclose(max(d), p @ d, atol=1e-9)
    return p, q, float(max(d)), d


def curve(q, level):
    out = []
    for angle in np.linspace(0, 2 * np.pi, 241):
        d = np.linalg.solve(np.vstack([CORNERS.T, np.ones(3)]), [np.cos(angle), np.sin(angle), 0])
        lo, hi = 0.0, min(-q[i] / d[i] for i in range(3) if d[i] < -1e-12)
        if divergence(np.maximum(q + hi * d, 0), q) <= level:
            out.append(np.maximum(q + hi * d, 0) @ CORNERS)   # the ray leaves the triangle before the level
            continue
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if divergence(np.maximum(q + mid * d, 0), q) < level else (lo, mid)
        out.append((q + lo * d) @ CORNERS)
    return [tuple(v) for v in out]


ONE, TWO = solve(LEFT), solve(RIGHT)
assert np.allclose(ONE[0], [0.4240, 0.4701, 0.1059], atol=6e-5) and np.allclose(ONE[3], 0.328844, atol=1e-6)
assert np.allclose(ONE[1], [0.3756, 0.4926, 0.1318], atol=6e-5)
assert np.allclose(TWO[0], [0.4822, 0.5178, 0], atol=6e-5)
assert np.allclose(TWO[1], [0.3893, 0.5107, 0.1], atol=6e-5)
assert np.allclose(TWO[3], [0.32198, 0.32198, 0.00037], atol=6e-6)

ALT = ("Two triangles with the outputs 1, 2 and 3 at the corners. In each a closed curve lies around a ring, the "
       "center q*, and dashed lines join the center with the rows. Left: the three rows lie on the curve. Right: the "
       "rows 1 and 2 lie on the curve, and the row 3 is a dot very near to the ring.")


@figure("p5-cpty-radius", size=(FULL, 2.4), panels=2, alt=ALT)
def radius(a, b):
    for c, w, (_, q, level, _) in ((a, LEFT, ONE), (b, RIGHT, TWO)):
        c.polygon([tuple(v) for v in CORNERS], color="ink", width=0.6)
        c.curve(curve(q, level), width=1.0)
        center = q @ CORNERS
        for k, row in enumerate(w):
            p = row @ CORNERS
            c.segment(tuple(center), tuple(p), color="ink", width=0.5, dash="dashed")
            c.point(tuple(p), color="accent", r=2.2)
            place = ("below left", "below right", "above" if c is a else "above right")[k]
            c.label(tuple(p), f"W_{k + 1}", pos=place, size="footnotesize", gap=4)
        c.point(tuple(center), color="ink", hollow=True, r=3)
        c.label(tuple(center), "q^*", pos="right" if c is a else "above left", size="footnotesize", gap=5)
        for v, name, pos in zip(CORNERS, "123", ("below left", "below right", "above")):
            c.label(tuple(v), name, pos=pos, size="footnotesize")
    a.caption = "all rows on the curve"
    b.caption = "the third row is inside"
