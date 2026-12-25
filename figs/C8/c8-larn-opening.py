"""C8, Chapter 10, fig:larn-opening. Two oscillators with the frequencies (1, 2) and (1, sqrt 2).

The curves are q1 = cos t, q2 = cos(nu t + 1). The program asserts that the first one closes after 2 pi and not
earlier (steps of 0.01), that the second does not return to its start within 1e-3 for 1 <= t <= 80, and that each
square of side 0.4 in the rectangle [-1, 1]^2 contains a point of the second curve.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def state(nu, t):
    return np.array([np.cos(t), np.cos(nu * t + 1), -np.sin(t), -nu * np.sin(nu * t + 1)])


R2 = math.sqrt(2)
assert np.abs(state(2, 2 * math.pi) - state(2, 0)).max() < 1e-12
t = np.arange(0.01, 2 * math.pi - 0.01, 0.01)
assert np.abs(state(2, t) - state(2, 0)[:, None]).max(axis=0).min() > 1e-3
t = np.arange(1, 80, 1e-3)
assert np.abs(state(R2, t) - state(R2, 0)[:, None]).max(axis=0).min() > 1e-3
x, y = state(R2, np.arange(0, 80, 1e-3))[:2]
cells = set(zip(np.minimum(4, ((x + 1) / 0.4).astype(int)), np.minimum(4, ((y + 1) / 0.4).astype(int))))
assert len(cells) == 25

ALT = ("Two square frames with the axes q1 and q2. Left: one smooth closed curve with a crossing, like a figure "
       "eight on its side with both loops bent up. Right: a long curve that crosses itself many times and fills the "
       "whole square with a net.")


@figure("c8-larn-opening", size=(5.1, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    for c, nu, T, w in ((a, 2, 2 * math.pi, style.CURVE), (b, R2, 80, style.VECTOR)):
        c.axes(-1.2, 1.2, -1.2, 1.2, xlabel="q^1", ylabel="q^2", xticks=(), yticks=(), zero="")
        c.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", width=style.CTRL, dash="dashed", closed=True)
        ts = np.linspace(0, T, int(T * 40) + 1)
        c.path([(math.cos(s), math.cos(nu * s + 1)) for s in ts], color="accent", width=w)
        c.point((1, math.cos(1)), color="ink", r=1.8)
