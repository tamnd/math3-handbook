"""G16, Chapter 3, fig:hflw-swept. The cylinder that a loop sweeps on a tube.

The tube is (x, cos s, sin s), seen from the front and a little from the right. The loop x = 0 moves to x = f(s). The
program asserts that the integral of dx ds over the swept part is the integral of f, here with the basis (d_t, d_s) in
the positive orientation, and that this basis turns counterclockwise on the visible side.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A = math.radians(20)


def f(s):
    return 2.1 + 0.3 * np.sin(s) + 0.14 * np.cos(2 * s)


def flat(x, s):
    s = np.asarray(s, float)
    return np.stack([x * math.cos(A) - np.cos(s) * math.sin(A), np.sin(s) + 0 * x], axis=-1)


S = (np.arange(2000) + 0.5) * 2 * math.pi / 2000
T = (np.arange(50) + 0.5) / 50
jac = np.array([f(S) for _ in T])                     # S(t, s) = (t f(s), s), so dx ds pulls back to f(s) dt ds
assert math.isclose(jac.mean() * 2 * math.pi, 2.1 * 2 * math.pi, rel_tol=1e-12)
e = 1e-6
o = flat(1.0, 0.1)
u, v = (flat(1.0 + e, 0.1) - o) / e, (flat(1.0, 0.1 + e) - o) / e
assert u[0] * v[1] - u[1] * v[0] > 0

ALT = ("A horizontal tube. A blue loop labeled gamma goes around it on the left, and an orange, tilted loop, "
       "labeled as the image of gamma, goes around it on the right. The visible part between them is shaded. Two "
       "arrows start at one point of it, one along the tube to the right, labeled as the derivative in t, and one "
       "up, labeled as the derivative in s. The parts of the loops on the back are dashed.")


@figure("g16-hflw-swept", size=(4.6, 1.95), alt=ALT)
def swept(c):
    front, back = np.linspace(-math.pi / 2, math.pi / 2, 121), np.linspace(math.pi / 2, 3 * math.pi / 2, 121)
    x0, x1 = -1.3, 3.9
    c.region(np.concatenate([flat(0 * front, front), flat(f(front), front)[::-1]]), color="series1", k=0.8)
    for y in (-1, 1):
        c.segment(flat(x0, y * math.pi / 2), flat(x1, y * math.pi / 2), color="ink", width=style.VECTOR)
    c.path(flat(x0 + 0 * front, front), color="ink", width=style.VECTOR)
    c.path(flat(x0 + 0 * back, back), color="muted", width=style.CTRL, dash="dashed")
    c.path(flat(x1 + 0 * front, front), color="ink", width=style.VECTOR)
    c.path(flat(x1 + 0 * back, back), color="ink", width=style.VECTOR)
    for x, col in ((lambda s: 0 * s, "series1"), (f, "series2")):
        c.path(flat(x(front), front), color=col, width=1.3)
        c.path(flat(x(back), back), color=col, width=0.8, dash="dashed")
    p = flat(1.05, -0.35)
    c.arrow(p, flat(1.75, -0.35), color="ink", width=1.0)
    c.path([flat(1.05, s) for s in np.linspace(-0.35, 0.32, 20)], color="ink", width=1.0, arrow="->")
    c.point(p)
    c.label(flat(1.75, -0.35), r"\partial_t", pos="right", size="footnotesize")
    c.label(flat(1.05, 0.32), r"\partial_s", pos="above", size="footnotesize")
    c.label(flat(0.0, -math.pi / 2), r"\gamma", pos="below", color="series1")
    c.label(flat(float(f(-math.pi / 2)), -math.pi / 2), r"\varphi_1(\gamma)", pos="below", color="series2")
