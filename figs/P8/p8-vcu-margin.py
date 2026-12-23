"""P8, Chapter 9, fig:vcu-margin. Labelled points with a margin, and the cost function between two indicators.

The program draws 60 points of the unit disc with a fixed seed, with the label 1 or -1 by the side of a line through 0,
keeps those with a distance of at least 0.2 from the line, and adds two points inside the strip. It checks the counts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

GAMMA = 0.2
W = np.array([math.cos(1.1), math.sin(1.1)])
rng = np.random.default_rng(8)
X = rng.uniform(-1, 1, (200, 2))
X = X[(np.sum(X * X, axis=1) <= 0.94) & (np.abs(X @ W) >= GAMMA + 0.05)][:46]
X = np.vstack([X, [0.12 * W + 0.5 * np.array([-W[1], W[0]]), -0.1 * W - 0.35 * np.array([-W[1], W[0]])]])
Y = np.sign(X @ W)
assert len(X) == 48 and np.all(Y * (X @ W) > 0) and np.sum(Y * (X @ W) < GAMMA) == 2
assert np.max(np.linalg.norm(X, axis=1)) <= 1 and math.isclose(np.linalg.norm(W), 1)


def phi(u):
    return min(1.0, max(0.0, 1 - u / GAMMA))


for u in np.linspace(-1, 1, 401):
    assert (u <= 0) <= phi(u) + 1e-12 and phi(u) <= (u < GAMMA) + 1e-9

ALT = ("(a) A disc with full dots on one side of a thick line and open dots on the other side. Two dashed lines are "
       "parallel to it, and two of the 48 points are between them. (b) A function that is 1 up to 0, falls in a "
       "straight line to 0 at gamma and stays 0. Two thin step functions fall at 0 and at gamma.")


def chord(h):
    r = math.sqrt(1 - h * h)
    v = np.array([-W[1], W[0]])
    return tuple(map(float, h * W - r * v)), tuple(map(float, h * W + r * v))


@figure("p8-vcu-margin", size=(0.9 * FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def margin(a, b):
    a.circle((0, 0), 1, color="muted", width=0.5)
    a.segment(*chord(0), color="accent", width=1.4)
    for h in (-GAMMA, GAMMA):
        a.segment(*chord(h), color="accent", width=0.8, dash="dashed")
    for x, y in zip(X, Y):
        a.point(tuple(map(float, x)), color="ink", r=1.5, hollow=y < 0)
    a.arrow((0, 0), tuple(map(float, 0.62 * W)), color="ink", width=0.9, label="w", pos="right")
    a.caption = "a line with a margin"
    b.axes(-0.7, 1.1, 0, 0.8, xlabel="u", ylabel="", xticks=[0, 0.4], xticklabels=["0", r"\gamma"], yticks=[],
           origin=(-0.7, 0), over=0.08)
    top = 0.6
    b.path([(-0.7, top), (0, top), (0, 0), (1.1, 0)], color="ink", width=0.5)
    b.path([(-0.7, top), (0.4, top), (0.4, 0), (1.1, 0)], color="ink", width=0.5)
    b.path([(-0.7, top), (0, top), (0.4, 0), (1.1, 0)], color="accent", width=1.6)
    b.label((-0.7, top), "1", pos="left", size="footnotesize")
    b.label((0.2, top / 2), r"\varphi", pos="below left", color="accent")
    b.caption = r"the function $\varphi$"
