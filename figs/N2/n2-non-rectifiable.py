"""N2, Chapter 3, fig:cur-non-rectifiable.

The curve gamma(t) = (t, t sin(1/t)) for 0 < t <= 0.4, with gamma(0) = (0, 0), between the dashed lines y = t and
y = -t. The dots are the points at the times t_k = 2/((2k + 1) pi), k = 1, 2, ..., where sin(1/t_k) = +-1 and the
curve touches the lines, joined by a polygon.

The method: the program samples the curve on a geometric grid that is dense near 0, checks that gamma(t_k) lies on
y = +-t_k with alternating signs, and checks that the polygon through the first 2000 dots is longer than 3 and that
the partial sums of t_k grow like (1/pi) ln k.
"""

import math

import numpy as np

from mhb.figlib import figure


def gamma(t):
    return np.array([t, t * math.sin(1 / t)]) if t > 0 else np.array([0.0, 0.0])


TS = np.concatenate([[0.0], np.geomspace(1e-3, 0.4, 3000)])
CURVE = [gamma(t) for t in TS]
TK = [2 / ((2 * k + 1) * math.pi) for k in range(1, 2001)]
for k, t in enumerate(TK[:50], start=1):
    assert abs(gamma(t)[1] - (-1) ** k * t) < 1e-12
DOTS = [gamma(t) for t in TK]
LONG = sum(np.linalg.norm(q - p) for p, q in zip(DOTS, DOTS[1:]))
assert LONG > 3 and abs(sum(TK) - (1 / math.pi) * math.log(2000)) < 0.05
SHOW = [p for p in DOTS if p[0] > 0.012]
ALT = ("A curve that starts at the origin and goes to the right, swinging up and down between two dashed lines "
       "y = t and y = -t that open from the origin like a wedge. Near the origin the swings become faster and "
       "smaller. Dots mark the points where the curve touches the dashed lines, and a polygon joins the dots.")


@figure("n2-non-rectifiable", size=(2.9, 2.8), aspect="auto", alt=ALT)
def non_rectifiable(c):
    c.axes(0, 0.41, -0.41, 0.41, xticks=(0.2, 0.4), yticks=(-0.4, 0.4), xlabel="t", ylabel="y")
    c.segment((0, 0), (0.41, 0.41), color="muted", width=0.6, dash="dashed")
    c.segment((0, 0), (0.41, -0.41), color="muted", width=0.6, dash="dashed")
    c.curve(CURVE, width=0.8)
    c.path([(0, 0)] + SHOW[::-1], color="ink", width=0.5)
    for p in SHOW:
        c.point(p, r=1.2)
    c.label((0.41, 0.41), "y = t", pos="above", size="small", color="muted")
    c.label((0.41, -0.41), "y = -t", pos="below", size="small", color="muted")
