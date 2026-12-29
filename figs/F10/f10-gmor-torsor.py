"""F10, Chapter 7, fig:gmor-torsor. The double cover of the circle as a torsor for Z/2.

The cover is the circle of the w, with p(w) = w^2, drawn as in fig:gira-slice: the point w = e^{i psi} sits at the
angle 2 psi and the radius 1.3 + 0.3 cos(psi), so the drawn curve runs twice around the base circle. Over the arc U
of the e^{i theta} with |theta| < 30 degrees the two sections are e^{i theta / 2} and its negative, swapped by the
action w -> -w. The program follows a square root w(theta) of e^{i theta}, chosen to move continuously from
w = e^{i pi / 4} at theta = pi / 2, over 400 steps of theta once around the circle. It checks that each step stays the
root nearest to the last one, that w(theta)^2 = e^{i theta}, and that the walk ends at -w, the other root.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

STEPS = 400
THETA0 = math.pi / 2
W0 = cmath.exp(0.25j * math.pi)
w = W0
for k in range(1, STEPS + 1):
    theta = THETA0 + 2 * math.pi * k / STEPS
    roots = [cmath.exp(0.5j * theta), -cmath.exp(0.5j * theta)]
    nxt = min(roots, key=lambda r: abs(r - w))
    assert abs(nxt - w) < 0.05 and abs(nxt * nxt - cmath.exp(1j * theta)) < 1e-12
    w = nxt
assert abs(w + W0) < 1e-12                                # the two roots end swapped

HALF = math.radians(30)
BASE = 0.55


def drawn(psi):
    r = 1.3 + 0.3 * np.cos(psi)
    return np.stack([r * np.cos(2 * psi), r * np.sin(2 * psi)], axis=-1)


PSI = np.linspace(0, 2 * math.pi, 721)

ALT = ("Two panels. In each, a small circle is the base and a closed curve runs twice around it, crossing itself "
       "once on the left. In the first, a colored arc U of the base on the right has two colored lifts, an outer one "
       "marked s and an inner one marked minus s. In the second, half of the curve is colored: it starts at a filled "
       "dot w on the outer strand at the top and ends at a hollow dot minus w on the inner strand at the top.")


@figure("f10-gmor-torsor", size=(FULL * 0.85, 2.2), panels=2, alt=ALT)
def torsor(a, b):
    for c in (a, b):
        c.view(-1.9, 1.95, -1.75, 1.75)
        c.path(drawn(PSI), color="muted", width=0.7, closed=True)
        c.circle((0, 0), BASE, color="ink", width=0.8)
    a.arc((0, 0), BASE, -30, 30, color="accent", width=2.0)
    a.label((BASE, 0), "U", pos="left", color="accent", size="footnotesize", gap=4)
    lift = np.linspace(-HALF / 2, HALF / 2, 40)
    a.path(drawn(lift), color="accent", width=2.0)
    a.path(drawn(lift + math.pi), color="accent", width=2.0)
    a.label(drawn(0.0), "s", pos="right", color="accent", size="footnotesize", gap=3)
    a.label(drawn(math.pi), "-s", pos="left", color="accent", size="footnotesize", gap=3)
    a.caption = "two sections over $U$"
    half = np.linspace(THETA0 / 2, THETA0 / 2 + math.pi, 361)
    b.path(drawn(half), color="accent", width=1.6)
    b.point(drawn(half[0]), color="accent", label="w", pos="above", gap=3, size="footnotesize")
    b.point(drawn(half[-1]), color="accent", hollow=True, label="-w", pos="below", gap=3, size="footnotesize")
    b.caption = "one loop ends at $-w$"
