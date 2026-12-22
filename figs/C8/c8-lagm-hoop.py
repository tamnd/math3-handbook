"""C8, Chapter 2, fig:lagm-hoop. The bead on a turning hoop and its equilibria (prop:lagm-hoop).

(a) The hoop of radius 1 with the bead at q* for Omega^2 R/g = 2, so cos q* = 1/2. The gravity is (0, -1) and the
centrifugal force is (2 sin q*, 0), in units of mg. The program asserts that their sum has no part along the hoop.
(b) The equilibria against s = Omega^2 R/g. With V(q) = -cos q - (s/2) sin^2 q the program asserts V' = 0 on the
branches q = 0, pi, +-arccos(1/s), and the sign of V'' that decides between a full and a dashed line.
"""

import math

import numpy as np

from mhb.figlib import figure, style

QS = math.acos(0.5)
G = np.array([0.0, -1.0])
CF = np.array([2 * math.sin(QS), 0.0])
TAN = np.array([math.cos(QS), math.sin(QS)])
assert abs((G + CF) @ TAN) < 1e-12


def d1(q, s):
    return math.sin(q) - s * math.sin(q) * math.cos(q)


def d2(q, s):
    return math.cos(q) - s * math.cos(2 * q)


SS = np.linspace(1.0, 4.0, 301)
for s in SS[1:]:
    qs = math.acos(1 / s)
    assert abs(d1(qs, s)) < 1e-12 and d2(qs, s) > 0 and d2(0, s) < 0 and d2(math.pi, s) < 0
for s in np.linspace(0, 0.99, 50):
    assert d2(0, s) > 0 and d2(math.pi, s) < 0

ALT = ("Two panels. The first shows a circle in a vertical plane with a dashed vertical axis and a turning arrow at "
       "its top. A bead sits at sixty degrees from the lowest point, with a downward arrow and an outward arrow whose "
       "sum points along the radius. The second shows the equilibria against the speed: the line at zero is full up "
       "to one and dashed after it, two full curves leave it there to both sides, and the line at pi is dashed.")


@figure("c8-lagm-hoop", size=(5.2, 2.5), panels=2, share=False, ratios=(1.0, 1.35), aspect="auto", alt=ALT)
def hoop(a, b):
    a.view(-1.25, 1.75, -1.6, 1.55)
    a.segment((0, -1.25), (0, 1.35), color="muted", width=style.CONSTR, dash="dashed")
    a.circle((0, 0), 1.0)
    p = np.array([math.sin(QS), -math.cos(QS)])
    a.segment((0, 0), tuple(p), color="muted", width=style.CTRL)
    a.angle((0, 0), (0, -1), tuple(p), "q_*", r=15)
    k = 0.42
    a.segment(tuple(p + k * G), tuple(p + k * (G + CF)), color="muted", width=style.CONSTR, dash="dashed")
    a.segment(tuple(p + k * CF), tuple(p + k * (G + CF)), color="muted", width=style.CONSTR, dash="dashed")
    a.arrow(tuple(p), tuple(p + k * G), color="ink", width=style.VECTOR)
    a.arrow(tuple(p), tuple(p + k * CF), color="ink", width=style.VECTOR)
    a.arrow(tuple(p), tuple(p + k * (G + CF)), color="ink", width=style.VECTOR)
    a.point(tuple(p), color="ink", r=2.6)
    a.path([(0.2 * math.cos(t), 1.2 + 0.07 * math.sin(t)) for t in np.linspace(-3.6, 0.5, 40)], color="ink",
           width=style.CTRL, arrow="->")
    a.label((0.2, 1.2), r"\Omega", pos="right", gap=3)

    b.axes(0, 4.9, -2.0, 3.6, xlabel=r"\Omega^2R/g", ylabel="q", xticks=(2, 3),
           yticks=(-math.pi / 2, math.pi / 2, math.pi), yticklabels=(r"-\pi/2", r"\pi/2", r"\pi"), origin=(0, 0))
    b.path([(0, 0), (1, 0)], color="accent", width=style.CURVE)
    b.path([(1, 0), (4, 0)], color="accent", width=style.CURVE, dash="dashed")
    b.path([(0, math.pi), (4, math.pi)], color="accent", width=style.CURVE, dash="dashed")
    up = [(1 / math.cos(q), q) for q in np.linspace(0, math.acos(0.25), 120)]
    b.curve(up)
    b.curve([(x, -y) for x, y in up])
    b.label(up[80], "q_*", pos="above left", gap=3)
    b.label((up[80][0], -up[80][1]), "-q_*", pos="below left", gap=3)
    b.point((1, 0), color="ink", r=1.8)
    b.label((1, 0), "1", pos="below left", size="footnotesize", gap=3)
