"""N20, Chapter 2, fig:lipf-opening. A function that is linear on each line through 0 but not differentiable there.

g(x, y) = x^2 y / (x^2 + y^2). The program checks g(r cos t, r sin t) = r cos^2 t sin t, for negative r too, and that the
slope in the direction of the diagonal is not the sum that a linear map gives.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def g(x, y):
    return x * x * y / (x * x + y * y)


def slope(t):
    return math.cos(t) ** 2 * math.sin(t)


for t in np.linspace(-3, 3, 41):
    for r in (-1, -0.3, 0.2, 1):
        assert math.isclose(g(r * math.cos(t), r * math.sin(t)), r * slope(t), abs_tol=1e-12)
assert math.isclose(slope(0), 0) and math.isclose(slope(math.pi / 2), 0, abs_tol=1e-12)
assert math.isclose(slope(math.pi / 4), 1 / (2 * math.sqrt(2)))
TOP = math.asin(1 / math.sqrt(3))
assert math.isclose(max(slope(t) for t in np.linspace(0, math.pi, 100001)), slope(TOP), abs_tol=1e-8)
assert math.isclose(slope(TOP), 2 / (3 * math.sqrt(3)))

N = 64
RIM = [(math.cos(t), math.sin(t), slope(t)) for t in (2 * math.pi * i / N for i in range(N + 1))]
ALT = ("Two panels. (a) A surface over the unit disc made of straight lines through the center. It rises on one side of an "
       "axis, falls on the other side, and is flat along both axes. (b) The curve of the slope against the angle from minus "
       "pi to pi. It has two humps above the axis and two below, and it is zero at the multiples of a quarter turn. A dashed "
       "line at the height zero is the slope of the zero function.")


@figure("n20-lipf-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, view=(-62, 30), alt=ALT)
def draw(one, two):
    for a, b in zip(RIM, RIM[1:]):
        one.polygon3([(0, 0, 0), a, b], fill="accent", k=0.8, opacity=0.9, edge=None)
        one.segment3((0, 0, 0), a, color="muted", width=0.3)
        one.segment3(a, b, color="accent", width=1.1)
    one.segment3((-1, 0, 0), (1, 0, 0), color="ink", width=0.8)
    one.segment3((0, -1, 0), (0, 1, 0), color="ink", width=0.8)
    one.arrow3((1, 0, 0), (1.35, 0, 0), color="ink", width=0.6, label="x")
    one.arrow3((0, 1, 0), (0, 1.4, 0), color="ink", width=0.6, label="y")
    one.arrow3((0, 0, 0), (0, 0, 0.75), color="ink", width=0.6, label="g")
    two.aspect = "auto"
    two.axes(-math.pi, math.pi, -0.45, 0.45, xlabel="", ylabel="", xticks=[-math.pi, math.pi], xticklabels=["", ""],
             yticks=[-0.4, 0.4], yticklabels=["", "0.4"], zero="", over=0.06)
    two.label((-math.pi, 0), r"-\pi", pos="above", size="footnotesize", gap=4)
    two.label((math.pi, 0), r"\pi", pos="below", size="footnotesize", gap=4)
    two.label((math.pi, 0), r"\theta", pos="right", gap=8)
    two.label((0, -0.4), "-0.4", pos="right", size="footnotesize", gap=4)
    ts = np.linspace(-math.pi, math.pi, 241)
    two.curve([(t, slope(t)) for t in ts], width=1.3)
    two.segment((-math.pi, 0), (math.pi, 0), color="ink", width=1.1, dash="dashed")
    for t, name in ((0, "0"), (math.pi / 2, r"\frac{\pi}{2}")):
        two.point((t, 0), r=1.7)
        two.label((t, 0), name, pos="below right" if t == 0 else "below", size="scriptsize", gap=3)
    two.label((TOP, slope(TOP)), r"\cos^2 \theta \sin \theta", pos="above right", size="scriptsize", gap=2)
