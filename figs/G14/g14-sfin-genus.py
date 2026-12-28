"""G14, Chapter 4, fig:sfin-genus. Three plane curves of degree 4 with the same arithmetic genus 3.

Left: (x^2/4 + y^2 - 1)(x^2 + y^2/4 - 1) = -E, a smooth curve. Middle: (x^2 + y^2)^2 = x^3 - 3xy^2, with a triple point.
Right: the two ellipses for E = 0, which meet in four points.
"""

import numpy as np

from mhb.figlib import FULL, figure

E = 0.12


def smooth(x, y):
    return (x * x / 4 + y * y - 1) * (x * x + y * y / 4 - 1) + E


# The first curve is a quadratic form G in x^2, y^2, z^2. It is smooth if G and its restrictions to the three
# coordinate lines have a discriminant that is not 0 and G is not 0 at the three corners.
G = np.array([[1 / 4, 17 / 32, -5 / 8], [17 / 32, 1 / 4, -5 / 8], [-5 / 8, -5 / 8, 1 + E]])
v = np.array([0.7, 1.3, 1.0])
assert np.isclose(v @ G @ v, smooth(np.sqrt(0.7), np.sqrt(1.3)))
assert abs(np.linalg.det(G)) > 1e-3 and all(abs(G[i, i]) > 0.1 for i in range(3))
assert all(abs(np.linalg.det(np.delete(np.delete(G, i, 0), i, 1))) > 1e-3 for i in range(3))


def ovals():
    t = np.linspace(-np.pi / 4, np.pi / 4, 4001)
    a, b = np.cos(t) ** 2 / 4 + np.sin(t) ** 2, np.cos(t) ** 2 + np.sin(t) ** 2 / 4
    d = (a + b) ** 2 - 4 * a * b * (1 + E)
    t, a, b, d = t[d >= 0], a[d >= 0], b[d >= 0], d[d >= 0]
    out, back = (np.sqrt((a + b + s * np.sqrt(d)) / (2 * a * b)) for s in (1, -1))
    r, u = np.concatenate([out, back[::-1]]), np.concatenate([t, t[::-1]])
    x, y = r * np.cos(u), r * np.sin(u)
    assert np.allclose(smooth(x, y), 0, atol=1e-9)
    x, y = x[::12], y[::12]
    return [(x, y), (-y, x), (-x, -y), (y, -x)]


s = np.linspace(0, np.pi, 241)
TX, TY = np.cos(3 * s) * np.cos(s), np.cos(3 * s) * np.sin(s)
assert np.allclose((TX**2 + TY**2) ** 2, TX**3 - 3 * TX * TY**2)
w = np.linspace(0, 2 * np.pi, 161)
CROSS = 2 / np.sqrt(5)
assert np.isclose(CROSS**2 / 4 + CROSS**2, 1)

ALT = ("Three pictures. Left: four separate ovals around a center, the real points of one smooth curve. Middle: a curve with "
       "three leaves that meet in one marked point. Right: two crossed ellipses that meet in four marked points. Each "
       "picture has the label p_a = 3.")


@figure("g14-sfin-genus", size=(FULL, 2.45), alt=ALT)
def genus(c):
    for x, y in ovals():
        c.polyline(list(zip(x, y)) + [(x[0], y[0])], color="series1", width=1.3)
    m, k = 5.6, 1.9
    c.polyline([(m + k * x - 0.3, k * y) for x, y in zip(TX, TY)], color="series2", width=1.3)
    c.point((m - 0.3, 0), color="ink", r=2.6)
    q = 11.0
    c.polyline([(q + 2 * np.cos(a), np.sin(a)) for a in w], color="series3", width=1.3)
    c.polyline([(q + np.cos(a), 2 * np.sin(a)) for a in w], color="series3", width=1.3)
    for i in (-1, 1):
        for j in (-1, 1):
            c.point((q + i * CROSS, j * CROSS), color="ink", r=2.6)
    for x in (0, m, q):
        c.label((x, -2.45), "p_a = 3", pos="below", size="small")
