"""N1, Chapter 12, fig:tech-trig-substitution. The substitution x = sin(theta).

(a) The point (cos t, sin t) on the unit circle with t = 0.7, and the right triangle with the sides sin t and cos t.
(b) The quarter disk under sqrt(1 - x^2) on [0, 1], with the area pi/4. The program checks the sides and the area.
"""

import math

from mhb.figlib import FULL, figure, style

T = 0.7
S, C = math.sin(T), math.cos(T)
assert abs(S - 0.644) < 1e-3 and abs(C - 0.765) < 1e-3 and abs(math.sqrt(1 - S * S) - C) < 1e-12
n = 20000
area = sum(math.sqrt(1 - ((k + 0.5) / n) ** 2) for k in range(n)) / n
assert abs(area - math.pi / 4) < 1e-5 and abs(math.pi / 4 - 0.785) < 1e-3


@figure("n1-trig-substitution", size=(FULL, 2.2), panels=2, aspect="equal", alt="Left: a quarter of the unit circle with a point at angle theta = 0.7 and the right triangle under it, with the vertical side x = sin theta and the horizontal side cos theta = square root of 1 minus x squared. Right: the quarter disk under the curve y = square root of 1 minus x squared from 0 to 1, shaded, with the area pi over 4.")
def trig_substitution(p, q):
    p.axes(-0.2, 1.15, -0.2, 1.15, xlabel="", ylabel="", xticks=[1], yticks=[1])
    p.arc((0, 0), 1, 0, 90, color="muted", width=style.CONSTR)
    P = (C, S)
    p.region([(0, 0), (C, 0), P], k=0.75)
    p.segment((0, 0), P, color="ink")
    p.segment((C, 0), P, color="accent", width=style.CURVE)
    p.segment((0, 0), (C, 0), color="ink", width=style.CURVE)
    p.right_angle((C, 0), (0, 0), P)
    p.angle((0, 0), (1, 0), P, label=r"\theta", r=14)
    p.point(P)
    p.label((C, 0.2), r"x = \sin\theta", pos="left", size="footnotesize")
    p.label((C / 2, 0), r"\sqrt{1 - x^2}", pos="below", size="footnotesize")
    p.label((C / 2, S / 2), r"1", pos="above left", size="footnotesize")
    p.caption = r"$x = \sin \theta$"
    q.axes(-0.2, 1.15, -0.2, 1.15, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    xs = [i / 200 for i in range(201)]
    q.region([(0, 0)] + [(x, math.sqrt(1 - x * x)) for x in xs], k=0.7)
    q.curve([(x, math.sqrt(1 - x * x)) for x in [math.sin(math.pi / 2 * i / 200) for i in range(201)]])
    q.label((0.42, 0.4), r"\pi/4", pos="center", size="footnotesize")
    q.label((0.75, math.sqrt(1 - 0.75**2)), r"y = \sqrt{1 - x^2}", pos="above right", size="footnotesize")
    q.caption = r"the quarter disk"
