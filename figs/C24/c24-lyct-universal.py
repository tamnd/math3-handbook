"""C24, Chapter 5, fig:lyct-universal. Sontag's law for two scalar systems with V = x^2 / 2 (Section 5.5).

(a) For x' = x^3 + u we have a = x^4 and b = x, and Sontag's formula gives k(x) = -x^3 - x sqrt(1 + x^4). The
dashed law -x^3 - x cancels the drift and adds -x. (b) For x' = x + x^2 u we have a = x^2 and b = x^3, and the
formula gives k(x) = -(1 + sqrt(1 + x^8)) / x, unbounded near 0. The program checks both formulas against the
general formula k = -(a + sqrt(a^2 + b^4)) / b at sample points, and checks the decrease a + b k = -sqrt(a^2 + b^4).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def sontag(a, b):
    if b == 0:
        return 0.0
    return -(a + math.sqrt(a * a + b ** 4)) / b


def ka(x):
    return -x ** 3 - x * math.sqrt(1 + x ** 4)


def kd(x):
    return -x ** 3 - x


def kb(x):
    return -(1 + math.sqrt(1 + x ** 8)) / x


for x in np.linspace(-1.5, 1.5, 61):
    if abs(x) < 1e-9:
        continue
    a1, b1 = x ** 4, x
    assert abs(sontag(a1, b1) - ka(x)) < 1e-9
    assert abs(a1 + b1 * ka(x) + math.sqrt(a1 * a1 + b1 ** 4)) < 1e-9
    a2, b2 = x * x, x ** 3
    assert abs(sontag(a2, b2) - kb(x)) < 1e-9 * max(1, abs(kb(x)))
    # closed loop of (b) is -x sqrt(1 + x^8)
    assert abs(x + x * x * kb(x) + x * math.sqrt(1 + x ** 8)) < 1e-9

XA = np.linspace(-1.2, 1.2, 161)
SA = [(x, ka(x)) for x in XA]
DA = [(x, kd(x)) for x in XA]
XR = np.linspace(0.245, 1.5, 160)
SBR = [(x, kb(x)) for x in XR]
SBL = [(-x, -kb(x)) for x in XR]
assert max(abs(y) for _, y in SBR) < 8.3

ALT = ("Two panels of a control law against the state x. Left: for x' = x^3 + u, Sontag's law is a solid decreasing "
       "curve through 0, reaching about 3.8 at x = -1.2 and -3.8 at x = 1.2, with the dashed law -x^3 - x a little "
       "closer to 0. Right: for x' = x + x^2 u, Sontag's law has two branches, near -8 just right of 0 and near 8 just "
       "left of 0. The right branch rises to about -2.4 at x = 1 and falls to about -4.1 at x = 1.5. The law is unbounded near 0.")


@figure("c24-lyct-universal", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def universal(left, right):
    left.view(-1.55, 1.75, -4.6, 4.6)
    left.axes(-1.35, 1.4, -4.2, 4.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-3, 3], over=0.2)
    left.curve(DA, color="muted", width=0.8, dash="dashed")
    left.curve(SA, color="accent")
    left.label((-1.1, ka(-1.1)), "k", pos="right", gap=4, color="accent")
    left.label((0.55, -2.6), r"-x^3 - x", pos="center")
    right.view(-1.75, 1.75, -9.2, 9.2)
    right.axes(-1.6, 1.6, -8.8, 8.8, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-8, -4, 4, 8], over=0.2)
    right.curve(SBR, color="accent")
    right.curve(SBL, color="accent")
    right.label((1.35, kb(1.35)), "k", pos="above right", gap=4, color="accent")
