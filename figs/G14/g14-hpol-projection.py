"""G14, Chapter 9, fig:hpol-projection. The rational quartic (1 : t : t^3 : t^4) projected from Q = (3 : 3 : 4 : -5).

In the chart 2x - 3y + 2z + w = 1 the curve is (1, t, t^3)/D with D = 2 - 3t + 2t^3 + t^4 > 0, and Q is the point at
infinity in the direction (3, 3, 4).
"""

import numpy as np

from mhb.figlib import FULL, figure

FORM = np.array([2.0, -3.0, 2.0, 1.0])
Q = np.array([3.0, 3.0, 4.0, -5.0])
assert np.isclose(FORM @ Q, 0)
assert max(np.roots([1, 2, 0, -3, 2]).imag) > 0 and all(abs(np.roots([1, 2, 0, -3, 2]).imag) > 1e-3)


def space(t):
    p = np.array([t**0, t, t**3, t**4])
    return p[:3] / (FORM @ p)


def shadow(p):
    """Coordinates of the plane, linear in p, that do not change in the direction of Q."""
    x, y, z = p
    a, b = y - x, 3 * z - 4 * x
    return np.array([-2 * b / 3 - 1, b - 7 * a - 0.5])


assert np.allclose(shadow(space(np.array(0.3)) + 0.7 * Q[:3]), shadow(space(np.array(0.3))))

PAIRS = []
for guess in ((-7.47, 0.991), (-2.097, 0.71), (-1.252, 0.087)):
    s = np.array(guess)
    for _ in range(20):               # Newton steps for the parameters of a double point
        h = 1e-6
        f = shadow(space(s[0])) - shadow(space(s[1]))
        j = np.array([(shadow(space(s[k] + h)) - shadow(space(s[k] - h))) / (2 * h) * (1 - 2 * k) for k in (0, 1)]).T
        s = s - np.linalg.solve(j, f)
    assert np.allclose(shadow(space(s[0])), shadow(space(s[1])), atol=1e-10) and abs(s[0] - s[1]) > 0.5
    chord = np.array([[1, t, t**3, t**4] for t in s] + [Q])
    assert np.linalg.matrix_rank(chord, tol=1e-6) == 2         # Q lies on the line through the two points
    PAIRS.append(s)
DOUBLE = np.array([shadow(space(s[0])) for s in PAIRS])
assert min(np.linalg.norm(DOUBLE[i] - DOUBLE[j]) for i in range(3) for j in range(i)) > 0.5
# A plane quartic has arithmetic genus 3 and the curve is rational, so three double points are all there are.
assert (4 - 1) * (4 - 2) // 2 == len(PAIRS)

T = 1.2 * np.tan(np.linspace(-np.pi / 2, np.pi / 2, 401)[1:-1])
CURVE = np.concatenate([np.zeros((3, 1)), space(T), np.zeros((3, 1))], axis=1)   # t = infinity gives the origin
assert np.allclose(space(np.array(1e7)), 0, atol=1e-6)

ALT = ("Left: a closed curve in space over a plane, and under it its shadow in the plane. Three dashed vertical lines each "
       "go from a double point of the shadow up through two different points of the curve in space. Right: the shadow seen "
       "from above, a closed plane curve that crosses itself in three marked points.")


def page(flat):
    u, v = flat
    return np.array([u + 0.35 * v, 0.36 * v])


def lifted(p):
    return page(shadow(p)) + np.array([0 * p[0], 1.7 + 1.9 * p[0]])


@figure("g14-hpol-projection", size=(FULL, 2.6), alt=ALT)
def projection(c):
    corners = [(-2.1, -2.4), (2.4, -2.4), (2.4, 1.7), (-2.1, 1.7)]
    c.region([tuple(page(p)) for p in corners], color="muted", k=0.93, edge="muted", width=0.6)
    c.polyline(page(shadow(CURVE)).T.tolist(), color="series2", width=1.2)
    for s, q in zip(PAIRS, DOUBLE):
        ends = sorted((lifted(space(t)) for t in s), key=lambda p: p[1])
        c.segment(tuple(page(q)), tuple(ends[1]), color="muted", width=0.9, dash="dashed")
        for p in ends:
            c.point(tuple(p), color="series1", r=2.4)
        c.point(tuple(page(q)), color="ink", r=2.4)
    c.polyline(lifted(CURVE).T.tolist(), color="series1", width=1.6)
    move = np.array([6.4, 1.6])
    c.region([tuple(np.array(p) + move) for p in corners], color="muted", k=0.93, edge="muted", width=0.6)
    c.polyline((shadow(CURVE).T + move).tolist(), color="series2", width=1.6)
    for q in DOUBLE:
        c.point(tuple(q + move), color="ink", r=2.8)
