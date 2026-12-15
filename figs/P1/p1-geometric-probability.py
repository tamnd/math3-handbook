"""P1, Chapter 1, fig:ps-buffon. Buffon's needle as a point uniform in a rectangle.

Panel (a): lines at distance d = 2 and 14 needles of length l = 1 from a fixed seed; the needles that cross a line
are in the accent. Panel (b): a needle is the pair (theta, x), the angle with the lines and the distance from its
centre to the nearest line, uniform in the rectangle [0, pi/2] x [0, d/2]. It crosses when x <= (l/2) sin theta,
the shaded region under the curve, of area l/2. The program checks the crossings of panel (a) against this rule
and the area by a Riemann sum.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

D, L = 2.0, 1.0
rng = random.Random(1777)
NEEDLES = []
for _ in range(14):
    cx, cy = rng.uniform(0.3, 7.7), rng.uniform(0.0, 2 * D)
    th = rng.uniform(0, math.pi)
    dx, dy = L / 2 * math.cos(th), L / 2 * math.sin(th)
    p, q = (cx - dx, cy - dy), (cx + dx, cy + dy)
    cross = math.floor(p[1] / D) != math.floor(q[1] / D)
    x = min(cy % D, D - cy % D)
    assert cross == (x <= L / 2 * math.sin(th))
    NEEDLES.append((p, q, cross))
assert any(n[2] for n in NEEDLES) and not all(n[2] for n in NEEDLES)
M = 2000
area = sum(L / 2 * math.sin((k + 0.5) * (math.pi / 2) / M) for k in range(M)) * (math.pi / 2) / M
assert abs(area - L / 2) < 1e-6

ALT = ("Two panels. (a) Three horizontal lines at distance d and fourteen short needles scattered over them; the "
       "needles that cross a line are in the accent. (b) A rectangle with theta from 0 to pi over 2 across and x "
       "from 0 to d over 2 up; the region under the curve x equals l over 2 times sine theta is shaded.")


@figure("p1-geometric-probability", size=(FULL, 2.3), panels=2, ratios=(1.5, 1), share=False, alt=ALT)
def buffon(a, b):
    for k in range(3):
        a.segment((0, k * D), (8, k * D), color="muted", width=0.6)
    for p, q, cross in NEEDLES:
        a.segment(p, q, color="accent" if cross else "ink", width=1.2 if cross else 0.8)
    a.brace((8.15, D), (8.15, 0), "d", size="footnotesize")
    a.caption = "needles on the lines"
    sx, sy = 2.0, 2.0
    W, Hh = math.pi / 2 * sx, D / 2 * sy
    pts = [(t * sx, L / 2 * math.sin(t) * sy) for t in [k * (math.pi / 2) / 60 for k in range(61)]]
    b.region([(0, 0)] + pts + [(W, 0)], k=0.75)
    b.polygon([(0, 0), (W, 0), (W, Hh), (0, Hh)], color="ink", width=0.6)
    b.curve(pts)
    b.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((W, 0), r"\tfrac{\pi}{2}", pos="below", size="footnotesize")
    b.label((0, Hh), r"\tfrac{d}{2}", pos="left", size="footnotesize")
    b.label((0, L / 2 * sy), r"\tfrac{\ell}{2}", pos="left", size="footnotesize")
    b.construction((0, L / 2 * sy), (W, L / 2 * sy), dash="dashed")
    b.label((W / 2, 0), r"\theta", pos="below", gap=4)
    b.label((0, Hh * 0.75), "x", pos="left", gap=6)
    b.label((W * 0.62, L / 2 * sy * 0.45), r"x \le \tfrac{\ell}{2}\sin\theta", pos="center", size="scriptsize")
    b.caption = r"the needle as a point $(\theta, x)$"
