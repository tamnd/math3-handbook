"""P5, Chapter 11, fig:ratd-lloyd. Lloyd's method for a normal variable and four points, after 0, 1 and 10 rounds.

A round moves each point to the mean of its cell and then finds the new cells. The program uses exact integrals of the
normal law and checks the squared errors 0.542, 0.312 and 0.136.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 0.0 if math.isinf(x) else math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def cell(a, b):
    p = 0.5 * (math.erfc(a / math.sqrt(2)) - math.erfc(b / math.sqrt(2)))
    return p, f(a) - f(b), p + (0 if math.isinf(a) else a * f(a)) - (0 if math.isinf(b) else b * f(b))


def edges(c):
    return [-math.inf, *((u + v) / 2 for u, v in zip(c, c[1:])), math.inf]


def error(c):
    e = edges(c)
    return sum(s - 2 * x * m + x * x * p for x, (p, m, s) in zip(c, (cell(a, b) for a, b in zip(e, e[1:]))))


def move(c):
    e = edges(c)
    return [m / p for p, m, _ in (cell(a, b) for a, b in zip(e, e[1:]))]


STATES = [[0.0, 1.0, 2.0, 3.0]]
for _ in range(10):
    STATES.append(move(STATES[-1]))
ERRORS = [error(c) for c in STATES]
assert all(b < a for a, b in zip(ERRORS, ERRORS[1:]))
assert np.allclose([ERRORS[0], ERRORS[1], ERRORS[10]], [0.5418, 0.3117, 0.1363], atol=6e-5)
assert np.allclose(STATES[1], [-0.5092, 0.9206, 1.8481, 2.8227], atol=6e-5)
assert np.allclose(STATES[10], [-1.1893, -0.0314, 0.9102, 1.9164], atol=6e-5)

ALT = ("Three copies of the bell curve of the normal law over the line from -3.4 to 3.4. Four full points on the line and three "
       "dashed vertical lines between them show the points and the ends of the cells. (a) The points are 0, 1, 2 and "
       "3, none of them on the left half. (b) The points are -0.51, 0.92, 1.85 and 2.82. (c) The points are -1.19, -0.03, "
       "0.91 and 1.92, now on both sides of the middle.")


@figure("p5-ratd-lloyd", size=(FULL, 1.6), panels=3, aspect="auto", alt=ALT)
def lloyd(*panels):
    for c, t in zip(panels, (0, 1, 10)):
        c.axes(-3.4, 3.4, 0, 0.44, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[], origin=(-3.4, 0), over=0.03,
               zero="0")
        c.curve([(x, f(x)) for x in np.linspace(-3.4, 3.4, 121)], color="muted", width=1.0)
        for e in edges(STATES[t])[1:-1]:
            c.segment((e, 0), (e, 0.42), color="ink", width=0.7, dash="dashed")
        for x in STATES[t]:
            c.point((x, 0), color="accent", r=2.4)
        c.caption = f"$t = {t}$"
