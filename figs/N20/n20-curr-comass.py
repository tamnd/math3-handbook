"""N20, Chapter 8, fig:curr-comass. Three unit spheres in the plane of a e12 + b e34, and the form dx12 + dx34 on two families of planes.

(a) The comass is max(|a|, |b|), the Euclidean norm is (a^2 + b^2)^(1/2) and the mass norm is |a| + |b|. The program checks the comass
of dx12 + dx34 against random planes. (b) For u = cos t e1 + sin t e3 and v = cos t e2 +- sin t e4 the values are 1 and cos 2t.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

OMEGA = np.zeros((4, 4))
OMEGA[0, 1] = OMEGA[2, 3] = 1
OMEGA -= OMEGA.T
rng = np.random.default_rng(8)
for _ in range(2000):
    q, _r = np.linalg.qr(rng.normal(size=(4, 2)))
    assert abs(q[:, 0] @ OMEGA @ q[:, 1]) <= 1 + 1e-12


def value(t, s):
    return np.array([math.cos(t), 0, math.sin(t), 0]) @ OMEGA @ np.array([0, math.cos(t), 0, s * math.sin(t)])


T = np.linspace(0, math.pi, 121)
assert np.allclose([value(t, 1) for t in T], 1) and np.allclose([value(t, -1) for t in T], np.cos(2 * T))
ALT = ("Two panels. (a) A square, a circle inside it that touches its sides, and a smaller square inside the circle that stands on "
       "a corner. (b) Two graphs over the angle theta from zero to pi: the constant one, and the cosine of two theta.")


@figure("n20-curr-comass", size=(FULL * 0.95, 2.35), panels=2, share=False, ratios=[1, 1.25], alt=ALT)
def draw(one, two):
    one.axes(-1, 1, -1, 1, xlabel=r"\lambda", ylabel=r"\mu", xticks=(), yticks=(), over=0.4, zero="")
    one.region([(1, 0), (0, 1), (-1, 0), (0, -1)], color="series2", k=0.8)
    one.path([(1, 1), (-1, 1), (-1, -1), (1, -1)], closed=True, color="series1", width=1.3)
    one.circle((0, 0), 1, color="ink", width=0.9)
    one.path([(1, 0), (0, 1), (-1, 0), (0, -1)], closed=True, color="series2", width=1.3)
    one.text((1.02, 0.86), "comass", pos="right", color="series1", gap=3)
    one.text((1.02, -0.6), "mass norm", pos="right", color="series2", gap=3)
    two.axes(0, math.pi, -1, 1, xlabel=r"\theta", ylabel="", xticks=(math.pi / 2, math.pi), yticks=(-1, 1),
             xticklabels=(r"\frac{\pi}{2}", r"\pi"), over=0.3, bare=("x" + "1.5708",))
    two.path([(0, 1), (math.pi, 1)], color="series1", width=1.4)
    two.path([(t, math.cos(2 * t)) for t in T], color="series2", width=1.4)
    two.label((1.6, 1), "+", pos="above", color="series1", gap=3)
    two.label((1.12, math.cos(2.24)), "-", pos="left", color="series2", gap=5)
