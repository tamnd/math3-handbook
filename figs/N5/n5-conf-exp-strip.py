"""N5, Chapter 9, fig:conf-exp-strip.

(a) The strip 0 < Im z < pi with the lines Im z = k pi/6 and the segments Re z = s for s = -1.5, -1, -0.5, 0, 0.5;
the left half strip is shaded. (b) Their images under e^z: rays at the angles k pi/6 and half circles of radius e^s,
from 0.223 to 1.649. The left half strip goes onto the upper half disc (shaded).

The method: the program checks the radii e^s, checks that e^z maps the segment Re z = s onto the half circle of radius
e^s and the line Im z = k pi/6 into the ray at that angle, and that points of the left half strip land in the upper
half disc.
"""

import cmath
import math

from mhb.figlib import FULL, figure

SS = (-1.5, -1.0, -0.5, 0.0, 0.5)
X0, X1 = -1.8, 0.8
assert [round(math.exp(s), 3) for s in (SS[0], SS[-1])] == [0.223, 1.649]
for s in SS:
    for j in range(61):
        w = cmath.exp(complex(s, math.pi * j / 60))
        assert abs(abs(w) - math.exp(s)) < 1e-12 and w.imag >= -1e-12
for k in range(7):
    for j in range(21):
        w = cmath.exp(complex(X0 + (X1 - X0) * j / 20, k * math.pi / 6))
        assert abs(cmath.phase(w) - k * math.pi / 6) < 1e-12 or k == 6
for x in (-1.7, -1.0, -0.1):
    for y in (0.1, 1.5, 3.0):
        w = cmath.exp(complex(x, y))
        assert abs(w) < 1 and w.imag > 0

ALT = ("Left: a horizontal strip of height pi with horizontal lines at the heights k pi/6 and five vertical segments; "
       "its left half is shaded. Right: the upper half plane with rays from 0 at the angles k pi/6 and five half "
       "circles around 0; the upper half of the unit disc is shaded.")


@figure("n5-conf-exp-strip", size=(FULL, 1.75), panels=2, share=False, aspect="equal", alt=ALT)
def exp_strip(a, b):
    a.view(-2.2, 1.25, -0.45, 3.55)
    a.region([(X0, 0), (0, 0), (0, math.pi), (X0, math.pi)], color="accent", k=0.85)
    a.axes(-2.0, 1.0, 0, 3.4, xlabel="x", ylabel="y", xticks=[-1], yticks=[], zero="")
    for k in range(7):
        y = k * math.pi / 6
        a.segment((X0, y), (X1, y), color="ink" if k in (0, 6) else "muted", width=1.0 if k in (0, 6) else 0.6)
    for s in SS:
        a.segment((s, 0), (s, math.pi), color="accent", width=0.8)
    a.label((X1, math.pi), r"\pi", pos="right")
    a.caption = "the strip"
    b.view(-2.1, 2.1, -0.4, 2.05)
    b.region([(math.cos(math.pi * j / 60), math.sin(math.pi * j / 60)) for j in range(61)], color="accent", k=0.85)
    b.axes(-2.0, 2.0, 0, 1.9, xlabel="u", ylabel="v", xticks=[-1, 1], yticks=[], zero="0")
    r0, r1 = math.exp(X0), math.exp(X1)
    for k in range(7):
        t = k * math.pi / 6
        b.segment((r0 * math.cos(t), r0 * math.sin(t)), (r1 * math.cos(t), r1 * math.sin(t)),
                  color="ink" if k in (0, 6) else "muted", width=1.0 if k in (0, 6) else 0.6)
    for s in SS:
        b.arc((0, 0), math.exp(s), 0, 180, color="accent", width=0.8)
    b.caption = "its image under $e^z$"
