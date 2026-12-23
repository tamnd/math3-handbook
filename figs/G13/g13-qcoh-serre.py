"""G13, Chapter 8, fig:qcoh-serre. The section (x_1/x_0)^3 times the powers of x_0 on the circle, where x_0 has a zero at pi/2."""

import math

from mhb.figlib import FULL, figure

W, H, STEP, TOP = 2.1, 1.15, 2.75, 3.0


def value(m, a):
    return math.sin(a) ** 3 * math.cos(a) ** (m - 3)


assert abs(value(3, math.pi / 2) - 1) < 1e-12 and all(abs(value(m, math.pi / 2 - 1e-3)) > 900 for m in range(3))

ALT = ("Four graphs over the interval from 0 to pi with a dashed vertical line at pi/2. The first three, for the exponents 0, 1 and 2 "
       "of x_0, go to infinity at the dashed line. The fourth, for the exponent 3, is a smooth hill of the height 1.")


@figure("g13-qcoh-serre", size=(FULL, 1.75), alt=ALT)
def serre(c):
    names = ("t", "x_0 t", "x_0^2 t", "x_0^3 t = x_1^3")
    for m, name in enumerate(names):
        x0 = STEP * m
        c.segment((x0 - 0.1, 0), (x0 + W + 0.1, 0), color="muted", width=0.5, layer=0)
        c.segment((x0 + W / 2, -H), (x0 + W / 2, H), color="muted", width=0.5, dash="dashed", layer=0)
        piece = []
        for k in range(401):
            a = math.pi * k / 400
            v = value(m, a) if m == 3 or k != 200 else math.inf
            if abs(v) <= TOP:
                piece.append((x0 + W * a / math.pi, H * v / TOP))
            elif piece:
                c.curve(piece[::4] + piece[-1:], color="accent", width=1.2)
                piece = []
        if piece:
            c.curve(piece[::4] + piece[-1:], color="accent", width=1.2)
        c.label((x0 + W / 2, H + 0.32), name, pos="center", size="footnotesize")
        for u, s in ((0, "0"), (W / 2, r"\pi/2"), (W, r"\pi")):
            c.label((x0 + u, -H - 0.28), s, pos="center", size="scriptsize", color="muted")
