"""G16, Chapter 4, fig:lagr-four. Four Lagrangian submanifolds: a curve, a torus, a graph and the graph of a map.

(a) A closed curve in the plane with a tangent line. (b) Level lines of H = p^2 / 2 - cos q in two phase planes, one
of them dark in each, with a tangent arrow. (c) The graph of S'(q) = q^2 - 1. (d) A parallelogram and its image under
a linear map of determinant 1. The program asserts the tangent directions and the equal areas.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def blob(t):
    r = 1 + 0.16 * np.cos(2 * t + 0.4) + 0.10 * np.sin(3 * t)
    return np.stack([1.25 * r * np.cos(t), r * np.sin(t)], axis=-1)


def H(q, p):
    return p * p / 2 - np.cos(q)


def level(e, n=161):
    """The closed level line H = e for -1 < e < 1, clockwise from the left end."""
    m = math.acos(-e)
    q = m * np.sin(np.linspace(-math.pi / 2, math.pi / 2, n))
    p = np.sqrt(np.maximum(0, 2 * (e + np.cos(q))))
    return np.concatenate([np.stack([q, p], axis=1), np.stack([q, -p], axis=1)[::-1][1:]])


def tangent(q, p):
    v = np.array([p, -math.sin(q)])
    return v / np.hypot(*v)


for e in (-0.7, -0.2, 0.3, 0.75):
    z = level(e)
    assert np.allclose(H(z[:, 0], z[:, 1]), e, atol=1e-9)
A = np.array([[0.75, 0.55], [-0.50, 0.0]])
A[1, 1] = (1 + A[0, 1] * A[1, 0]) / A[0, 0]
assert math.isclose(np.linalg.det(A), 1)
V, W = np.array([1.05, 0.15]), np.array([0.30, 0.90])
cross = lambda a, b: a[0] * b[1] - a[1] * b[0]
assert math.isclose(cross(A @ V, A @ W), cross(V, W))
S1 = lambda q: q * q - 1
assert all(math.isclose(S1(q), ((q + 1e-5) ** 3 / 3 - (q - 1e-5) ** 3 / 3) / 2e-5 - 1, abs_tol=1e-8)
           for q in (-1.5, 0.2, 1.4))

ALT = ("Four panels. The first has a closed curve with a straight line that touches it. The second has two "
       "coordinate planes side by side. Each has gray ovals around the origin, one dark oval and an arrow that "
       "touches the dark oval. The third has a parabola that opens upward and meets the horizontal axis at two "
       "points. The fourth has two shaded parallelograms, and an arrow with the name phi goes from the first one "
       "to the second one.")


@figure("g16-lagr-four", size=(5.3, 3.5), panels=4, cols=2, ratios=(1, 1.45), share=False, alt=ALT)
def four(a, b, c, d):
    t = np.linspace(0, 2 * math.pi, 241)
    z = blob(t)
    a.region(z[:-1], color="accent")
    a.path(z[:-1], color="accent", width=style.CURVE, closed=True)
    s = -0.55
    p, v = blob(s), (blob(s + 1e-5) - blob(s - 1e-5)) / 2e-5
    v = v / np.hypot(*v)
    side = (z - p) @ np.array([-v[1], v[0]])
    assert side.min() > -1e-3      # the curve stays on one side of the line
    a.segment(p - 1.0 * v, p + 1.0 * v, color="ink", width=1.0)
    a.point(p, r=2.0)
    a.label(blob(3.9), "L", pos="below left")
    for j, (x, e, q0, up) in enumerate(((-2.75, -0.2, 0.55, 1), (2.75, 0.3, -0.7, -1))):
        for lev in (-0.7, -0.2, 0.3, 0.75):
            if lev != e:
                b.path(level(lev)[:-1] + [x, 0], color="muted", width=style.GRID, closed=True)
        b.path(level(e)[:-1] + [x, 0], color="accent", width=1.4, closed=True)
        b.path([(x - 2.45, 0), (x + 2.6, 0)], color="ink", width=style.AXIS, arrow="->")
        b.path([(x, -2.0), (x, 2.45)], color="ink", width=style.AXIS, arrow="->")
        b.label((x + 2.6, 0), f"q_{j + 1}", pos="below", size="footnotesize")
        b.label((x, 2.45), f"p_{j + 1}", pos="right", size="footnotesize")
        w = np.array([q0, up * math.sqrt(2 * (e + math.cos(q0)))])
        assert math.isclose(H(*w), e)
        b.arrow(w + [x, 0], w + [x, 0] + 1.25 * tangent(*w), color="ink", width=1.1)
        b.point(w + [x, 0], r=2.0)
    c.path([(-1.75, 0), (1.95, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -1.25), (0, 1.75)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.95, 0), "q", pos="below")
    c.label((0, 1.75), "p", pos="right")
    q = np.linspace(-1.58, 1.58, 121)
    c.curve(np.stack([q, S1(q)], axis=1))
    for x, s in ((-1, "-1"), (1, "1")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), s, pos="below right" if x > 0 else "below left", size="footnotesize")
    c.label((0.5, S1(0.5)), "p = S'(q)", pos="below right", size="footnotesize")
    O = np.array([0.0, 0.0])
    for o, v, w, nv, nw in ((O, V, W, "v", "w"),
                            (np.array([3.1, 0.35]), A @ V, A @ W, r"d\varphi\,v", r"d\varphi\,w")):
        d.region([o, o + v, o + v + w, o + w], color="accent", k=0.8)
        d.path([o + v, o + v + w, o + w], color="muted", width=style.CTRL, dash="dashed")
        d.arrow(o, o + v, color="ink", width=1.1)
        d.arrow(o, o + w, color="ink", width=1.1)
        d.label(o + v / 2, nv, pos="below" if o is O else "below left", size="footnotesize")
        d.label(o + w / 2, nw, pos="left" if o is O else "above left", size="footnotesize", gap=3)
        d.point(o, r=2.0)
    x = np.linspace(0, 1, 30)
    d.path(np.stack([1.5 + 0.95 * x, 0.95 + 0.6 * x * (1 - x)], axis=1), color="accent", width=1.2, arrow="->")
    d.label((1.97, 1.1), r"\varphi", pos="above")
    a.caption = "a curve"
    b.caption = "two pendulums"
    c.caption = "the graph of a derivative"
    d.caption = "a map that keeps the area"
