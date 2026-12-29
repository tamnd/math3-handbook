"""G26, Chapter 2, fig:cbod-arc. The two short arcs in the proof of thm:cbod-complete-width.

We take w = 1, the least width d = 0.5 in the direction u = e_2, q = 0, p = d u and the partner q' with
|p - q'| = w and s = <q', u> = 0.05. The program checks |q' - w u| > w, the formula
|q' - w u|^2 = w^2 + (w - d)(w + d - 2 s), that both centres have the distance w from 0 and from q', and that one
short arc has points below the line <x, u> = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

w, d, s = 1.0, 0.5, 0.05
p = np.array([0.0, d])
qq = np.array([math.sqrt(w * w - (d - s) ** 2), s])
assert abs(np.linalg.norm(p - qq) - w) < 1e-12
far = np.linalg.norm(qq - np.array([0.0, w])) ** 2
assert abs(far - (w * w + (w - d) * (w + d - 2 * s))) < 1e-12 and far > w * w
r = np.linalg.norm(qq)
e = qq / r
f = np.array([-e[1], e[0]])
hh = math.sqrt(w * w - r * r / 4)
arcs = []
for sg in (1, -1):
    c = (r / 2) * e + sg * hh * f
    assert abs(np.linalg.norm(c) - w) < 1e-12 and abs(np.linalg.norm(c - qq) - w) < 1e-12
    a0 = math.atan2(-c[1], -c[0])
    a1 = math.atan2(qq[1] - c[1], qq[0] - c[0])
    da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    assert abs(da) < math.pi
    t = np.linspace(a0, a0 + da, 60)
    arcs.append(np.array([c + w * np.array([math.cos(x), math.sin(x)]) for x in t]))
low = [a[:, 1].min() for a in arcs]
assert min(low) < -0.05 and max(low) > -1e-9

ALT = ("A horizontal strip between the dashed lines <x,u> = 0 and <x,u> = d. The point q is the origin on the lower "
       "line, p lies above it on the upper line, and q' lies to the right inside the strip, at distance w from p. "
       "Two arcs of radius w join q to q'. The upper arc stays in the strip; the lower arc dips below the line "
       "<x,u> = 0.")


@figure("g26-cbod-arc", size=(FULL, 1.9), alt=ALT)
def arc(c):
    c.segment((-0.5, 0), (1.6, 0), color="ink", width=0.6, dash="dashed")
    c.segment((-0.5, d), (1.6, d), color="ink", width=0.6, dash="dashed")
    c.label((1.6, 0), r"\langle x, u \rangle = 0", pos="right")
    c.label((1.6, d), r"\langle x, u \rangle = d", pos="right")
    for a in arcs:
        c.curve(a)
    c.segment(tuple(p), tuple(qq), color="ink", width=0.8)
    c.label(tuple((p + qq) / 2), "w", pos="above right")
    c.arrow((-0.3, 0.05), (-0.3, 0.55), label="u", pos="left")
    c.point((0, 0), label="q = 0", pos="below left")
    c.point(tuple(p), label="p", pos="above left")
    c.point(tuple(qq), label="q'", pos="above right")
