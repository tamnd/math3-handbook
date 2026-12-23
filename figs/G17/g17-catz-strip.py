"""G17, Chapter 9, fig:catz-strip.

(a) A plane strip between two lines with a segment that crosses it. (b) Three parallel lines of space with the path
of the proof that three such lines fit together without a shift. The strips between them are drawn in an oblique view.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

D = 1.5
P0, Q0 = (0.5, 0.0), (3.3, D)


def on(t):
    return (P0[0] + t * (Q0[0] - P0[0]), P0[1] + t * (Q0[1] - P0[1]))


# (b) the triangle of the three lines in the plane at a right angle to them, and the parameters on the path
D1, D2, D3 = 1.3, 1.5, 1.2
A = D1 + D2 + D3
SLOPE, SHIFT = 0.72, 0.55
STOPS = [0.0, D1 * SLOPE, (D1 + D3) * SLOPE - SHIFT, A * SLOPE - SHIFT]
for d, s, shift in ((D1, STOPS[1] - STOPS[0], 0), (D3, STOPS[2] - STOPS[1], SHIFT), (D2, STOPS[3] - STOPS[2], 0)):
    assert math.isclose(math.hypot(d, s + shift), d * math.sqrt(1 + SLOPE**2))
# c_1 and c_2 in the triangle with the sides D1, D3, D2; c is in the origin
U = (D1**2 - D3**2 + D2**2) / (2 * D2)
CROSS = {"c": (0.0, 0.0), "c_1": (U, math.sqrt(D1**2 - U**2)), "c_2": (D2, 0.0)}
assert math.isclose(math.dist(CROSS["c_1"], CROSS["c_2"]), D3)
ALT = ("(a) A shaded strip between the lines c and c'. A coloured segment runs from P on the lower line over p and q to "
       "Q on the upper line. (b) Three parallel lines c, c_1 and c_2 in space with shaded strips between them. A "
       "coloured path starts on c, touches c_1 and c_2 and comes back to c. Its end lies before a hollow point, at the "
       "distance b.")


def put(name, t):
    # the oblique view: t along the lines, the cross section is seen from the side
    u, v = CROSS[name]
    return (t + 0.42 * u, 0.62 * u + 1.05 * v)


@figure("g17-catz-strip", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def strip(a, b):
    a.view(-0.15, 4.25, -0.75, 2.2)
    a.path([(0, 0), (4, 0), (4, D), (0, D)], color=None, closed=True, fill=tint("muted", 0.86))
    a.path([(0, 0), (4, 0)], color="ink", width=1.1)
    a.path([(0, D), (4, D)], color="ink", width=1.1)
    a.path([P0, Q0], color="accent", width=1.8)
    for p, name, pos in ((P0, "P", "below"), (on(0.33), "p", "above left"), (on(0.7), "q", "above left"),
                         (Q0, "Q", "above")):
        a.point(p, name, pos=pos, r=1.8)
    a.path([(3.75, 0), (3.75, D)], color="muted", width=0.6, arrow="<->")
    a.label((3.75, D / 2), "D", pos="left")
    a.label((2.0, 0), "c", pos="below")
    a.label((1.6, D), "c'", pos="above")
    lo, hi = -0.35, 3.1
    b.view(lo - 0.45, hi + 1.05, -0.65, 2.0)
    for n, m, k in (("c", "c_2", 0.93), ("c_1", "c_2", 0.8), ("c", "c_1", 0.88)):
        b.path([put(n, lo), put(n, hi), put(m, hi), put(m, lo)], color=None, closed=True, fill=tint("muted", k),
               opacity=0.7)
    for n in CROSS:
        b.path([put(n, lo), put(n, hi)], color="ink", width=1.1)
        b.label(put(n, hi), n, pos="right")
    way = [put("c", STOPS[0]), put("c_1", STOPS[1]), put("c_2", STOPS[2]), put("c", STOPS[3])]
    b.path(way, color="accent", width=1.8)
    for p in way:
        b.point(p, r=1.8)
    end = put("c", A * SLOPE)
    b.point(end, hollow=True, r=1.8)
    b.label(way[0], "c(0)", pos="below", gap=4, size="footnotesize")
    b.label(way[3], "c(as-b)", pos="below", gap=4, size="footnotesize")
    b.label(end, "c(as)", pos="below right", gap=4, size="footnotesize")
    a.caption = "the strip"
    b.caption = "three parallel lines"
