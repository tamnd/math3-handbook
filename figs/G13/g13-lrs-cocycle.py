"""G13, Chapter 1, fig:lrs-cocycle. Three open sets with a triple overlap, and the three isomorphisms over it.

The program checks that the centre lies in all three discs. The shaded triangle with round sides is the triple overlap.
"""

import math

from mhb.figlib import FULL, figure, tint

R = 1.0
S = 0.72            # the distance of the centres from the origin
C = [(S * math.cos(math.radians(a)), S * math.sin(math.radians(a))) for a in (210, 90, -30)]
inside = lambda x, p: math.hypot(x[0] - p[0], x[1] - p[1]) <= R + 1e-9
assert all(inside((0, 0), p) for p in C)


def triple():
    """The boundary of the intersection of the three discs, by the smallest radius in each direction."""
    pts = []
    for k in range(240):
        u = (math.cos(2 * math.pi * k / 240), math.sin(2 * math.pi * k / 240))
        r = min((u[0] * p[0] + u[1] * p[1]) + math.sqrt((u[0] * p[0] + u[1] * p[1]) ** 2 - S * S + R * R) for p in C)
        pts.append((r * u[0], r * u[1]))
    assert all(inside(x, p) for x in pts for p in C)
    return pts


ALT = ("Left: three discs U_1, U_2 and U_3 that overlap in pairs, with the shaded triple overlap U_123 in the middle. Right: a "
       "triangle with the sheaves F_1 and F_3 below and F_2 above. The arrow phi_12 goes from F_1 up to F_2, the arrow phi_23 "
       "from F_2 down to F_3, and the arrow phi_13 from F_1 directly to F_3.")


@figure("g13-lrs-cocycle", size=(FULL, 2.4), panels=2, alt=ALT)
def cocycle(c, d):
    c.path(triple(), color=None, closed=True, fill=tint("accent", 0.7), layer=0)
    for i, p in enumerate(C):
        c.circle(p, R, color="accent", width=1.0)
        c.label((p[0] * 1.95, p[1] * 1.95 if i == 1 else p[1] * 1.7), f"U_{i + 1}", pos="center")
    c.label((0, 0), "U_{123}", pos="center", size="footnotesize")

    P = [(-1.25, -0.85), (0.0, 0.95), (1.25, -0.85)]
    for i, p in enumerate(P):
        d.label(p, rf"\mathcal{{F}}_{i + 1}", pos="center")

    def go(i, j, name, pos, t=0.2):
        a = tuple(x + t * (y - x) for x, y in zip(P[i], P[j]))
        b = tuple(y + t * (x - y) for x, y in zip(P[i], P[j]))
        d.arrow(a, b, color="accent", width=0.9)
        d.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), name, pos=pos, gap=4)

    go(0, 1, r"\varphi_{12}", "above left")
    go(1, 2, r"\varphi_{23}", "above right")
    go(0, 2, r"\varphi_{13} = \varphi_{23} \circ \varphi_{12}", "below", 0.14)
