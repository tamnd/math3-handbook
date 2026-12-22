"""C8, Chapter 7, fig:hmec-magnetic. One motion of a charge and its momenta (e = m = 1, B = 1 toward the reader).

(a) The orbit x = 1 + cos t, y = -sin t. (b) The curves of m v = (y, 1 - x), of p = m v + A with A = (-y, x)/2, and of
p with A = (0, x). The program asserts the equation x'' = x' x B, the two formulas for p, and Hamilton's equations for
both potentials by finite differences.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def pos(t):
    return np.array([1 + math.cos(t), -math.sin(t)])


def vel(t):
    x, y = pos(t)
    return np.array([y, 1 - x])


POT = (lambda x: np.array([-x[1], x[0]]) / 2, lambda x: np.array([0.0, x[0]]))


def ham(k, x, p):
    w = p - POT[k](x)
    return w @ w / 2


def mom(k, t):
    return vel(t) + POT[k](pos(t))


h = 1e-5
for t in np.linspace(0, 6, 25):
    v = vel(t)
    assert np.allclose((pos(t + h) - pos(t - h)) / (2 * h), v, atol=1e-9)
    assert np.allclose((vel(t + h) - vel(t - h)) / (2 * h), (v[1], -v[0]), atol=1e-9)
    x, y = pos(t)
    assert np.allclose(mom(0, t), (y / 2, 1 - x / 2)) and np.allclose(mom(1, t), (y, 1))
    assert abs(np.linalg.norm(mom(0, t) - (0, 0.5)) - 0.5) < 1e-12
    for k in (0, 1):
        x, p = pos(t), mom(k, t)
        e = np.eye(2) * h
        assert np.allclose([(ham(k, x, p + d) - ham(k, x, p - d)) / (2 * h) for d in e], v, atol=1e-8)
        dp = (mom(k, t + h) - mom(k, t - h)) / (2 * h)
        assert np.allclose([-(ham(k, x + d, p) - ham(k, x - d, p)) / (2 * h) for d in e], dp, atol=1e-8)

T0 = -0.75
ALT = ("Two panels. In the first one a circle through the origin with its center on the x axis, with arrows that run "
       "clockwise, a dot and the velocity at the dot. In the second one a circle about the origin, a circle of half "
       "the size inside it that touches it at the top, and a dashed horizontal segment that touches both at the top. "
       "Each of the three curves has a dot.")


@figure("c8-hmec-magnetic", size=(5.2, 2.6), panels=2, share=False, alt=ALT)
def charge(a, b):
    ts = np.linspace(0, 2 * math.pi, 241)
    a.axes(-0.3, 2.3, -1.25, 1.35, xlabel="x", ylabel="y", xticks=(1,), yticks=(), zero="", over=0.15)
    a.curve([tuple(pos(t)) for t in ts])
    a.path([tuple(pos(t)) for t in np.linspace(2.2, 2.45, 8)], color="accent", width=style.CURVE, arrow="->")
    x0, v0 = pos(T0), vel(T0)
    a.arrow(tuple(x0), tuple(x0 + 0.62 * v0), color="ink", width=style.VECTOR, label=r"m\mathbf{v}", pos="right")
    a.point(tuple(x0), r=1.8)
    b.axes(-1.25, 1.25, -1.25, 1.35, xlabel="p_x", ylabel="p_y", xticks=(), yticks=(), zero="", over=0.15)
    b.path([tuple(vel(t)) for t in ts], color="ink", width=style.VECTOR)
    b.curve([tuple(mom(0, t)) for t in ts])
    b.curve([(-1, 1), (1, 1)], dash="dashed")
    for k, z in ((0, v0), (1, mom(0, T0)), (2, mom(1, T0))):
        b.point(tuple(z), r=1.8)
    b.label((math.cos(-0.6), math.sin(-0.6)), r"m\mathbf{v}", pos="below right", size="footnotesize", gap=3)
    b.label((-0.5, 0.5), "p", pos="left", color="accent", size="footnotesize", gap=3)
    b.label((-1, 1), "p", pos="left", color="accent", size="footnotesize", gap=3)
