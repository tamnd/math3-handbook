"""G8, Chapter 10, fig:scc-octagon.

The regular octagon with the angle pi/4 in the disc model, from g8chadkit.py. The side s_k lies in the direction 45 k degrees, between
the corners v_k and v_{k+1}. (a) The arrows show the gluing of s_{k+4} to s_k: the corner v_{k+4} goes to v_{k+1}. (b) The octagon P,
its images a_k P for the eight side pairings, and the axis of a_0.
"""

import math

from g8chadkit import IN8, OCT, Disc, arc, dist, glue
from mhb.figlib import FULL, figure

V = [OCT[k - 1] for k in range(8)]                 # v_k is in the direction 45 k - 22.5 degrees
assert abs(2 * IN8 - 3.05714) < 1e-5
for k in range(8):
    assert abs(glue(k, V[(k + 4) % 8]) - V[(k + 1) % 8]) < 1e-9 and abs(glue(k, V[(k + 5) % 8]) - V[k]) < 1e-9
    assert abs(dist(V[k], V[(k + 1) % 8]) - 2 * IN8) < 1e-7
ALT = ("Two discs with a curved octagon in the middle. In the left one opposite sides carry arrows of the same colour. In the "
       "right one eight smaller images surround the octagon, and a dashed line crosses the disc from left to right.")
COLOURS = ("series1", "series2", "series3", "series4")


def side(k, n=40):
    return arc(V[k % 8], V[(k + 1) % 8], n)


@figure("g8-scc-octagon", size=(FULL, 2.7), panels=2, share=True, alt=ALT)
def picture(a, b):
    d = Disc(a)
    a.region([(z.real, z.imag) for k in range(8) for z in side(k)[:-1]], color="muted", k=0.9)
    for k in range(4):
        # the word a b^-1 c d^-1 a^-1 b c^-1 d: the sides 0 and 2 run with the boundary, the sides 1 and 3 against it
        for j in (k, k + 4):
            pts = side(j)
            with_boundary = (j < 4) == (k % 2 == 0)
            pts = pts if with_boundary else pts[::-1]
            d.path(pts, color=COLOURS[k], width=1.5)
            d.path(pts[:24], color=COLOURS[k], width=1.5, arrow="->")
            m = pts[20]
            d.label(m * 1.2, "abcd"[k], pos="center", color=COLOURS[k], size="normalsize")
    for z in V:
        d.dot(z, r=1.6)
    e = Disc(b)
    b.region([(z.real, z.imag) for k in range(8) for z in side(k)[:-1]], color="series1", k=0.8)
    for k in range(8):
        for j in range(8):
            if j != (k + 4) % 8:
                e.path([glue(k, z) for z in side(j, 16)], color="muted", width=0.6)
        e.path(side(k), color="ink", width=1.1)
    e.seg(-1 + 0j, 1 + 0j, color="series2", width=0.9, dash="densely dashed")
    r = math.tanh(IN8 / 2)
    e.path([-r + 0j, r + 0j], color="series2", width=1.7)
    e.dot(0j, "P", pos="above")
    e.label(complex(0.83, 0), "a_0P", pos="above", size="footnotesize")
