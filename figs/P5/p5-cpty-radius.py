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


def between(small, large, q, level):
    """The law on the segment from small to large with this divergence from q."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if divergence((1 - mid) * small + mid * large, q) < level else (lo, mid)
    return (1 - lo) * small + lo * large


def curve(q, level):
    """The arc from the lower side of the triangle around q and back to this side, where r_3 = 0."""
    foot = np.array([q[0], q[1], 0]) / (q[0] + q[1])   # the law on this side that is nearest to q
    assert divergence(foot, q) < level < min(divergence(np.eye(3)[i], q) for i in range(3))
    right, left = (between(foot, np.eye(3)[i], q, level) for i in (1, 0))
    out = [right]
    for angle in np.linspace(-np.pi / 2, 3 * np.pi / 2, 481):
        d = np.linalg.solve(np.vstack([CORNERS.T, np.ones(3)]), [np.cos(angle), np.sin(angle), 0])
        end = np.maximum(q + min(-q[i] / d[i] for i in range(3) if d[i] < -1e-12) * d, 0)
        if divergence(end, q) > level:
            out.append(between(q, end, q, level))
        else:
            assert end[2] < 1e-9   # only rays to the lower side leave the triangle before the level
    out.append(left)
    assert np.allclose([divergence(r, q) for r in out], level, atol=1e-9)
    return [tuple(r @ CORNERS) for r in out]


ONE, TWO = solve(LEFT), solve(RIGHT)
assert np.allclose(ONE[0], [0.4240, 0.4701, 0.1059], atol=6e-5) and np.allclose(ONE[3], 0.328844, atol=1e-6)
assert np.allclose(ONE[1], [0.3756, 0.4926, 0.1318], atol=6e-5)
assert np.allclose(TWO[0], [0.4822, 0.5178, 0], atol=6e-5)
assert np.allclose(TWO[1], [0.3893, 0.5107, 0.1], atol=6e-5)
assert np.allclose(TWO[3], [0.32198, 0.32198, 0.00037], atol=6e-6)

ALT = ("Two triangles with the outputs 1, 2 and 3 at the corners. In each an arc goes from the lower side around a "
       "ring, the center q*, and back to this side. Dashed lines join the center with the rows. Left: the three rows "
       "lie on the arc. Right: the rows 1 and 2 lie on the arc, and the row 3 is a dot inside the ring.")


@figure("p5-cpty-radius", size=(FULL, 2.4), panels=2, alt=ALT)
def radius(a, b):
    for c, w, (_, q, level, _) in ((a, LEFT, ONE), (b, RIGHT, TWO)):
        c.polygon([tuple(v) for v in CORNERS], color="ink", width=0.6)
        c.curve(curve(q, level), width=1.0)
        center = q @ CORNERS
        for row in w:
            c.segment(tuple(center), tuple(row @ CORNERS), color="ink", width=0.5, dash="dashed")
        c.point(tuple(center), color="ink", hollow=True, r=4)
        for k, row in enumerate(w):
            x, y = row @ CORNERS
            c.point((x, y), color="accent", r=2.2 if k < 2 or c is a else 1.7)
            if k < 2:   # inside the curve, above the dashed line
                c.label((x + (0.2 if k == 0 else -0.2), y + 0.13), f"W_{k + 1}", pos="center", size="footnotesize")
            else:
                c.label((x, y), "W_3", pos="above" if c is a else "above left", size="footnotesize", gap=5)
        c.label(tuple(center), "q^*", pos="above right", size="footnotesize", gap=5)
        for v, name, pos in zip(CORNERS, "123", ("below left", "below right", "above")):
            c.label(tuple(v), name, pos=pos, size="footnotesize")
    a.caption = "all rows on the curve"
    b.caption = "the third row is inside"
