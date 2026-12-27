"""G16, Chapter 10, fig:nsqz-radial. The slow function g on the ball with r = 1.2 and the maximum 3.5, and its frequency.

The program computes g by summation from the formula of the text and asserts its maximum and that the frequency is
below 1.
"""

import math

import numpy as np

from mhb.figlib import figure

AREA, W, TOP = math.pi * 1.44, 0.2, 3.5


def step(t):
    s = np.clip(t, 1e-3, 1 - 1e-3)
    return np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, 1 / (1 + np.exp(np.clip(1 / s - 1 / (1 - s), -500, 500)))))


THETA = TOP / (AREA - 3 * W)
rate = lambda u: THETA * step((u - W) / W) * step((AREA - W - u) / W)
u = np.linspace(0, AREA, 40001)
mid = (u[1:] + u[:-1]) / 2
g = np.concatenate([np.cumsum((rate(mid) * np.diff(u))[::-1])[::-1], [0.0]])
assert math.isclose(g[0], TOP, rel_tol=1e-8) and TOP > math.pi and rate(u).max() < 0.9
assert math.isclose(THETA, 0.892, abs_tol=5e-4)

ALT = ("Two panels. On the left a blue curve that is flat at the height 3.5, then falls almost as a straight line and "
       "reaches 0 before the end of the axis. A dashed line from the same height falls a little faster. On the "
       "right an orange curve that rises fast from 0, is flat below a dashed line at the height 1, and falls back to "
       "0 near the end.")


@figure("g16-nsqz-radial", size=(5.0, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.axes(0, 4.7, 0, 3.6, xlabel="u", ylabel="g(u)", xticks=(1, 2, 3, 4), yticks=(1, 2, 3), zero="0", over=0.3)
    a.path([(0, TOP), (TOP, 0)], color="muted", width=0.8, dash="dashed")
    a.path(np.stack([u, g], axis=-1)[::200], color="series1", width=1.4)
    a.view(-0.5, 5.4, -0.5, 4.5)
    b.axes(0, 4.7, 0, 1.1, xlabel="u", ylabel="-g'(u)", xticks=(1, 2, 3, 4), yticks=(1,), zero="0", over=0.12)
    b.path([(0, 1), (4.7, 1)], color="muted", width=0.8, dash="dashed")
    b.path(np.stack([u, rate(u)], axis=-1)[::100], color="series2", width=1.4)
    b.view(-0.5, 5.4, -0.15, 1.4)
