"""G1, Chapter 10, fig:metz-hilbert-cube. The two steps of the proof of thm:metz-urysohn.

Panel (a): a good pair (B, B') with B = (-1, 1) and B' = (-2, 2) on a line, and the graph of the Urysohn function
g(t) = min(1, max(0, 2 - |t|)), which is 1 on the closure of B and 0 outside B'. The program checks these values.
Panel (b): the box [0, 1] x [0, 1/2] x [0, 1/3] in an oblique projection, the first three coordinates of the
Hilbert cube, with a closed curve inside it as the image of X. The program checks that the curve lies in the box.
"""

import math

from mhb.figlib import FULL, figure


def g(t):
    return min(1.0, max(0.0, 2 - abs(t)))


assert all(g(t) == 1 for t in (-1, -0.5, 0, 1)) and all(g(t) == 0 for t in (-3, -2, 2, 2.5))
SIDES = (1.0, 0.5, 1 / 3)
S = 3.2  # drawing units per unit of length
DEPTH = (0.55, 0.32)  # the direction of the third axis in the drawing, per drawing unit


HIDDEN = (0, 0, SIDES[2])  # the corner behind the box


def proj(p):
    x, y, z = p
    return (S * x + S * DEPTH[0] * z * 1.4, S * y + S * DEPTH[1] * z * 1.4)


def curve(t):
    return (0.5 + 0.38 * math.cos(t), 0.25 + 0.18 * math.sin(t) + 0.03 * math.cos(3 * t),
            1 / 6 + 0.12 * math.sin(2 * t))


TS = [2 * math.pi * k / 160 for k in range(160)]
assert all(0 < c < s for t in TS for c, s in zip(curve(t), SIDES))
ALT = ("Two panels. Left: a horizontal line with two nested intervals B inside B prime, and above it the graph of a "
       "function that is 1 over the closure of B, falls linearly to 0 at the ends of B prime, and is 0 outside. "
       "Right: a box drawn in perspective, with edges labelled 1, one half and one third, and a closed curve "
       "inside it labelled F of X.")


@figure("g1-metz-hilbert-cube", size=(FULL, 2.1), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def cube(a, b):
    a.segment((-3, 0), (3, 0), color="ink", width=0.6)
    a.path([(-3, 0), (-2, 0), (-1, 1.4), (1, 1.4), (2, 0), (3, 0)], color="accent", width=1.2)
    a.segment((-1, -0.25), (1, -0.25), color="accent", width=1.6)
    a.segment((-2, -0.5), (2, -0.5), color="muted", width=1.2)
    a.label((-1, -0.25), r"\overline{B}", pos="left", size="scriptsize")
    a.label((-2, -0.5), "B'", pos="left", size="scriptsize")
    a.label((-1, 1.4), "1", pos="left", size="scriptsize")
    a.label((2.4, 0.4), "g", pos="center", size="footnotesize", color="accent")
    a.view(-3.2, 3.2, -0.9, 1.7)
    box = [(x, y, z) for x in (0, SIDES[0]) for y in (0, SIDES[1]) for z in (0, SIDES[2])]
    for p in box:
        for q in box:
            if sum(u != v for u, v in zip(p, q)) == 1 and p < q:
                hidden = HIDDEN in (p, q)
                b.segment(proj(p), proj(q), color="muted" if hidden else "ink", width=0.6,
                          dash="dashed" if hidden else "solid")
    b.path([proj(curve(t)) for t in TS], color="accent", width=1.1, closed=True)
    b.label(proj(curve(0.0)), "F(X)", pos="right", size="scriptsize", color="accent")
    b.label(proj((0.5, 0, 0)), "1", pos="below", size="scriptsize")
    b.label(proj((0, 0.25, 0)), r"\tfrac12", pos="left", size="scriptsize")
    b.label(proj((SIDES[0], 0, SIDES[2] / 2)), r"\tfrac13", pos="below right", size="scriptsize")
