"""A15, Chapter 1, fig:prim-projective-line. An element of PGL_2(5) from the images of three points.

The program lists all elements of PGL_2(5) and checks that exactly one has the three chosen images, and that it is the map
x -> 1/(x + 1)."""

import math

from mhb.figlib import WIDE, figure

INF = 5


def image(m, x):
    a, b, c, d = m
    u, v = (a, c) if x == INF else ((a * x + b) % 5, (c * x + d) % 5)
    return INF if v == 0 else u * pow(v, -1, 5) % 5


R5 = range(5)
MAPS = {tuple(image((a, b, c, d), x) for x in range(6))
        for a in R5 for b in R5 for c in R5 for d in R5 if (a * d - b * c) % 5}
assert len(MAPS) == 120
F = [g for g in MAPS if (g[0], g[1], g[INF]) == (1, 3, 0)]
assert len(F) == 1 and F[0] == tuple(image((0, 1, 1, 1), x) for x in range(6)) == (1, 3, 2, 4, INF, 0)
F = F[0]

R = 1.7
ANG = [150, 90, 30, -30, -90, -150]
POS = [(1.45 * R * math.cos(math.radians(t)), R * math.sin(math.radians(t))) for t in ANG]
SIDE = ["above left", "above", "below left", "below right", "below", "below left"]
ALT = ("Six points 0, 1, 2, 3, 4 and infinity on an oval, clockwise. Solid arrows go from 0 to 1, from 1 to 3 and from infinity to "
       "0. Dashed arrows go from 3 to 4 and from 4 to infinity. The point 2 has a dashed loop.")


@figure("a15-prim-projective-line", size=(WIDE, 2.2), alt=ALT)
def projective_line(c):
    c.path([(1.45 * R * math.cos(2 * math.pi * k / 96), R * math.sin(2 * math.pi * k / 96)) for k in range(96)],
           closed=True, color="light", width=0.8)
    for x in range(6):
        chosen = x in (0, 1, INF)
        kw = dict(color="ink" if chosen else "accent", dash="solid" if chosen else "dashed", width=1.3, arrow="->")
        p, q = POS[x], POS[F[x]]
        if x == F[x]:
            s = 0.42
            pts = [(p[0] + s + s * math.cos(math.radians(t)), p[1] + s * math.sin(math.radians(t)))
                   for t in range(160, -161, -8)]
            c.path(pts, **kw)
            continue
        d = math.dist(p, q)
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.path([(p[0] + 0.1 * u[0], p[1] + 0.1 * u[1]), (q[0] - 0.13 * u[0], q[1] - 0.13 * u[1])], **kw)
    for x, p in enumerate(POS):
        c.point(p, r"\infty" if x == INF else str(x), pos=SIDE[x], r=2.2)
