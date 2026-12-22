"""G13, Chapter 1, fig:lrs-stalks. The map f(x) = x^2: one stalk of G is carried back to two points, and the preimage of an interval.

The program checks that the two preimage intervals are the preimage of V.
"""

import math

from mhb.figlib import WIDE, figure

X0 = 1.3
Y0 = X0 * X0
V = (Y0 - 0.6, Y0 + 0.6)
I = (math.sqrt(V[0]), math.sqrt(V[1]))
for k in range(-300, 301):
    x = k / 100
    assert (V[0] < x * x < V[1]) == (I[0] < x < I[1] or -I[1] < x < -I[0])

T, B = 0.0, -1.7                # the heights of the two lines
ALT = ("Above, the line X with the points -x and x. Below, the line Y with the point x^2 in an interval V. Arrows go from -x and "
       "from x down to x^2. Around -x and x lie the two intervals of the preimage of V. A column of dots, the stalk of G at x^2, "
       "stands at x^2, and equal columns stand above -x and above x.")


@figure("g13-lrs-stalks", size=(WIDE, 2.7), alt=ALT)
def stalks(c):
    def column(x, y, s):
        c.segment((x, y + s * 0.14), (x, y + s * 0.8), color="accent", width=0.6)
        for i in range(4):
            c.point((x, y + s * (0.2 + 0.18 * i)), color="accent", r=1.5)

    c.segment((-2.4, T), (2.9, T), color="ink", width=0.7)
    c.segment((-2.4, B), (2.9, B), color="ink", width=0.7)
    c.label((2.9, T), "X", pos="right")
    c.label((2.9, B), "Y", pos="right")
    for a, b in ((I[0], I[1]), (-I[1], -I[0])):
        c.segment((a, T), (b, T), color="accent", width=2.6)
    c.segment((V[0], B), (V[1], B), color="accent", width=2.6)
    for s in (-1, 1):
        p, q = (s * X0, T), (Y0, B)
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        a = tuple(u + 0.13 / d * (v - u) for u, v in zip(p, q))
        b = tuple(v + 0.13 / d * (u - v) for u, v in zip(p, q))
        c.arrow(a, b, color="muted", width=0.8)
        column(s * X0, T, 1)
        c.label((s * X0, T + 0.8), r"(f^{-1}\mathcal{G})_{%s}" % ("x" if s > 0 else "-x"), pos="above", size="footnotesize")
        c.point(p, color="ink")
    c.label((-X0, T), "-x", pos="below left", size="footnotesize")
    c.label((X0 + 0.12, T), "x", pos="below right", size="footnotesize")
    column(Y0, B, -1)
    c.point((Y0, B), color="ink")
    c.label((Y0, B - 0.8), r"\mathcal{G}_{x^2}", pos="below", size="footnotesize")
    c.label((V[0], B), "V", pos="below", size="footnotesize")
    c.label((0.1, (T + B) / 2 + 0.2), "f", pos="above right", size="footnotesize")
