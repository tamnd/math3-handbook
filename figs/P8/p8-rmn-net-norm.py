"""P8, Chapter 6, fig:rmn-net-norm. A quadratic form on the unit circle and its values on a net.

The symmetric matrix S has the rows (2, 0.8) and (0.8, -1) and the eigenvalues 2.2 and -1.2. The net has 14 points
with equal angles, so each point of the circle is within 2 sin(pi/28) = 0.22 of the net. The program checks the
eigenvalues, the radius of the net, the largest absolute value 2.06 on the net, and the inequality of the lemma.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = np.array([[2, 0.8], [0.8, -1]])
K = 14


def form(t):
    x = np.array([math.cos(t), math.sin(t)])
    return float(x @ S @ x)


assert np.allclose(np.linalg.eigvalsh(S), [-1.2, 2.2])
assert 2 * math.sin(math.pi / (2 * K)) < 0.25
NET = [2 * math.pi * k / K for k in range(K)]
BEST = max(abs(form(t)) for t in NET)
assert math.isclose(BEST, 2.06, abs_tol=5e-3)
assert BEST <= 2.2 <= 2 * BEST

ALT = ("A wave with two periods over the angle from 0 to 2 pi, between -1.2 and 2.2. Fourteen dots with equal "
       "distances are on the wave. Two dashed lines near the top are at 2.2 and a little lower.")


@figure("p8-rmn-net-norm", size=(0.85 * FULL, 1.7), aspect="auto", alt=ALT)
def net_norm(c):
    c.axes(0, 2 * math.pi, -1.4, 2.4, xlabel="", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1, 2], over=0.15)
    c.label((2 * math.pi + 0.15, 0), r"\varphi", pos="right")
    for y in (2.2, BEST):
        c.segment((0, y), (2 * math.pi, y), color="muted", width=0.7, dash="dashed")
    c.curve([(float(t), form(t)) for t in np.linspace(0, 2 * math.pi, 201)], color="accent")
    for t in NET:
        c.point((t, form(t)), color="ink", r=1.8)
