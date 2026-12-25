"""F9, Chapter 11, fig:dsdt-separation. Shrinking pieces of two disjoint analytic sets."""

import math

from mhb.figlib import FULL, figure, tint

A, B = (2.6, 1.6, 1.7, 1.05), (7.6, 1.6, 1.7, 1.05)
C = (2.6, 1.6, 2.25, 1.45)
P, Q = (3.2, 1.55), (7.0, 1.65)
SHRINK = [0.95, 0.62, 0.36]
assert C[0] + C[2] < B[0] - B[2]  # C does not meet B
assert P[0] + SHRINK[-1] < Q[0] - SHRINK[-1]


def oval(a, b, r, s, n=90):
    return [(a + r * math.cos(2 * math.pi * k / n), b + s * math.sin(2 * math.pi * k / n)) for k in range(n)]


ALT = ("Two shaded ovals, A on the left and B on the right. A larger dashed oval C contains A and does not meet B. "
       "Inside A are smaller and smaller ovals around a point x, and inside B are smaller and smaller ovals around a "
       "point x'. A dotted box around x and a dotted box around x' do not meet.")


@figure("f9-dsdt-separation", size=(FULL * 0.85, 2.0), alt=ALT)
def separation(c):
    c.polygon(oval(*C), color="accent", width=1.2, fill=None, dash="dashed")
    for o, name, x in ((A, "A", 1.4), (B, "B", 8.75)):
        c.polygon(oval(*o), color="ink", width=0.9, fill=tint("accent", 0.88))
        c.label((x, 1.6), name, pos="center", size="footnotesize")
    c.label((C[0] - C[2] * 0.72, C[1] + C[3] * 0.72), "C", pos="above left", size="footnotesize", color="accent", gap=3)
    for p, name in ((P, "x"), (Q, "x'")):
        for r in SHRINK:
            c.polygon(oval(p[0], p[1], r, 0.72 * r), color="muted", width=0.8)
        c.point(p, color="ink", r=1.9)
        c.label(p, name, pos="below", size="scriptsize", gap=2)
        w, h = 0.5, 0.42
        c.path([(p[0] - w, p[1] - h), (p[0] + w, p[1] - h), (p[0] + w, p[1] + h), (p[0] - w, p[1] + h)], color="accent",
               width=0.9, dash="dotted", closed=True)
