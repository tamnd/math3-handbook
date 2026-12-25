"""N2, Chapter 4, fig:tot-linear-approximation-rn.

The relative error E(h) = |f(a + h) - f(a) - Df(a) h| / |h| of f(x, y) = e^x cos y at a = (0, 0), with
Df(a) h = h_1, for h = r (cos theta, sin theta) and 0 < r <= 0.5. Thin lines for 12 directions theta = k pi/6,
and a thick line for the largest value over all directions, taken over 721 directions.

The method: the program checks that the partial derivatives of f at 0 are 1 and 0, so that Df(a) h = h_1, and that
the largest error divided by r tends to 1/2 as r tends to 0, the value of |cos 2 theta| / 2 at theta = 0. So the
largest error tends to 0 at the rate r.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(x, y):
    return math.exp(x) * math.cos(y)


def err(r, t):
    h1, h2 = r * math.cos(t), r * math.sin(t)
    return abs(f(h1, h2) - 1 - h1) / r


H = 1e-6
assert abs((f(H, 0) - f(-H, 0)) / (2 * H) - 1) < 1e-8 and abs((f(0, H) - f(0, -H)) / (2 * H)) < 1e-8
R = np.linspace(0.005, 0.5, 100)
DIRS = np.linspace(0, 2 * math.pi, 12, endpoint=False)
ALL = np.linspace(0, 2 * math.pi, 721)
TOP = [max(err(r, t) for t in ALL) for r in R]
assert abs(max(err(1e-4, t) for t in ALL) / 1e-4 - 0.5) < 1e-3
assert all(TOP[i] < TOP[i + 1] for i in range(len(R) - 1))
ALT = ("A graph with r from 0 to 0.5 on the horizontal axis and the relative error on the vertical axis. Several "
       "thin curves, one for each direction, start at 0 at the origin and grow with r, some faster than others. A "
       "thick curve above all of them is the largest error over all directions; it also starts at 0 and grows about "
       "like r/2, up to about 0.3 at r = 0.5.")


@figure("n2-linear-approximation-rn", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def errors(c):
    top = max(TOP)
    c.axes(0, 0.5, 0, top * 1.05, xlabel="r", ylabel="", xticks=(0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0.1, 0.2, 0.3),
           over=0.03)
    for t in DIRS:
        c.path([(r, err(r, t)) for r in R], color="muted", width=0.5)
    c.path(list(zip(R, TOP)), color="accent", width=1.4)
    c.label((0.5, TOP[-1]), r"\max_\theta", pos="right", size="small", color="accent")
    c.label((0.0, top * 1.05), r"\text{relative error}", pos="right", size="small")
