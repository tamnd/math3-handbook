"""A15, Chapter 4, fig:tnsf-cycles. A cycle of length 5 of g on the cosets of H, with the only correction in the last step.

The model is G = Z/15 with H = {0, 5, 10}, g = 1 and s = 0."""

import math

from mhb.figlib import WIDE, figure, tint

REP = [k % 15 for k in range(5)]
assert len({t % 5 for t in REP}) == 5 and all(REP[k] + 1 == REP[k + 1] for k in range(4))
assert (REP[4] + 1) % 5 == 0 and REP[4] + 1 != REP[0]
ALT = ("A wide box on top and four circles, together a ring of the five cosets. The box, for the coset sH, has a filled dot s and a hollow dot g to the 5 times s. "
       "The circles have one filled dot each: gs, g squared s, g cubed s and g to the 4 times s, clockwise. Arrows with the letter g "
       "join the filled dots in this order. The last arrow, from g to the 4 times s, is thick and ends at the hollow dot. A dashed arrow in the "
       "box goes from s to the hollow dot.")


def shorten(p, q, a, b):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1])


@figure("a15-tnsf-cycles", size=(WIDE, 3.0), alt=ALT)
def cycles(c):
    rx, ry = 3.3, 2.0
    mid = [(rx * math.sin(2 * math.pi * k / 5), ry * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    c.rounded_rect(-1.25, ry - 0.45, 1.25, ry + 0.75, 0.3, color="muted", width=0.8, fill=tint("accent", 0.9))
    for x, y in mid[1:]:
        c.circle((x, y), 0.42, color="muted", width=0.8, fill=tint("accent", 0.9))
    s, last = (0.8, ry), (-0.8, ry)
    dots = [s] + mid[1:]
    for k in range(4):
        p, q = shorten(dots[k], dots[k + 1], 0.13, 0.13)
        c.arrow(p, q, width=0.9)
    p, q = shorten(dots[4], last, 0.13, 0.13)
    c.arrow(p, q, color="accent", width=1.6)
    c.arrow((0.67, ry), (-0.67, ry), color="accent", width=1.0, dash="dashed")
    c.label((0, ry + 0.02), "s^{-1}g^5s", pos="above", size="scriptsize")
    for k, p in enumerate(dots):
        c.point(p, color="accent", r=3.0)
        name = ("s", "gs", "g^2s", "g^3s", "g^4s")[k]
        where = ("above", "right", "right", "left", "left")[k]
        c.label((p[0] + (0.42 if where == "right" else -0.42 if where == "left" else 0), p[1] + (0.06 if k == 0 else 0)), name,
                pos=where, size="small")
    c.point(last, color="ink", r=3.0, hollow=True)
    c.label((last[0], last[1] + 0.06), "g^5s", pos="above", size="small")
    c.label((0, ry + 1.0), "sH", pos="center", size="small")
    for k in range(5):
        a, b = dots[k], last if k == 4 else dots[k + 1]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        c.label((m[0] * 0.86, m[1] * 0.86 if k != 2 else m[1] + 0.1), "g", pos="center" if k != 2 else "above", size="small")
