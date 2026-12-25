"""N13, Chapter 6, fig:hml-octaves. Octaves and dyadic rectangles.

Left: the circles |xi| = 2^j, with one octave shaded. Right: the lines xi_i = +-2^j, with two dyadic rectangles shaded.
"""

import math

from mhb.figlib import FULL, figure

B = 4.4
J = range(-3, 3)
A = (2.0, 4.0, 1.0, 2.0)          # 2 <= xi_1 < 4, 1 <= xi_2 < 2
C = (-0.5, -0.25, -4.0, -2.0)     # -1/2 < xi_1 <= -1/4, -4 < xi_2 <= -2
for x0, x1, y0, y1 in (A, C):
    for u, v in ((x0, x1), (y0, y1)):
        lo, hi = sorted((abs(u), abs(v)))
        assert hi == 2 * lo and math.log2(lo) == int(math.log2(lo))


def ring(r, n=120):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


ALT = ("Two panels. Left: circles around 0 with radii 1/8 to 4, each twice the last. The ring between radii 1 and 2 is "
       "shaded. Right: horizontal and vertical lines at the same distances from the axes. Two rectangles between them are "
       "shaded, a wide one in the first quadrant and a tall thin one in the third.")


@figure("n13-hml-octaves", size=(FULL * 0.92, 2.45), panels=2, share=True, alt=ALT)
def octaves(o, r):
    o.region(ring(2), color="accent", k=0.72)
    o.region(ring(1), color="white", k=0)
    for j in J:
        o.polygon(ring(2.0 ** j), color="accent", width=0.7)
    for x0, x1, y0, y1 in (A, C):
        r.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.6)
    for j in J:
        for s in (2.0 ** j, -2.0 ** j):
            r.segment((s, -4), (s, 4), color="accent", width=0.5)
            r.segment((-4, s), (4, s), color="accent", width=0.5)
    for c in (o, r):
        c.axes(-B, B, -B, B, xlabel=r"\xi_1", ylabel=r"\xi_2", xticks=(), yticks=(), over=0.35, zero="")
    o.caption = "octaves"
    r.caption = "dyadic rectangles"
