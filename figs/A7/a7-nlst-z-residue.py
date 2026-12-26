"""A7, Chapter 6, fig:nlst-z-residue. The maximal ideal (2, x^2 + x + 1) of Z[x] and its residue field.

Left: the monic polynomials of degree 1 and 2 over F_2, filled when irreducible, with lines from each product to its
factors. Right: the field F_2[x]/(x^2 + x + 1) with the arrows of multiplication by theta. The program multiplies all pairs
of polynomials of degree 1 modulo 2, and computes theta 1, theta theta and theta (theta + 1).
"""

import math

from mhb.figlib import FULL, figure

LIN = {"x": (0, 1), "x + 1": (1, 1)}   # the constant term first
QUAD = {"x^2": (0, 0, 1), "x^2 + x": (0, 1, 1), "x^2 + 1": (1, 0, 1), "x^2 + x + 1": (1, 1, 1)}


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] = (out[i + j] + u * v) % 2
    return tuple(out)


FACTORS = {q: sorted({n for f, a in LIN.items() for g, b in LIN.items() if mul(a, b) == c for n in (f, g)})
           for q, c in QUAD.items()}
assert FACTORS == {"x^2": ["x"], "x^2 + x": ["x", "x + 1"], "x^2 + 1": ["x + 1"], "x^2 + x + 1": []}


def theta(a, b):
    """theta (a + b theta) = b theta^2 + a theta = b + (a + b) theta, since theta^2 = theta + 1."""
    return (b, (a + b) % 2)


assert theta(1, 0) == (0, 1) and theta(0, 1) == (1, 1) and theta(1, 1) == (1, 0) and theta(0, 0) == (0, 0)

ALT = ("Two pictures. Left: a lower row with the filled points x and x + 1, and an upper row with x^2, x^2 + x and "
       "x^2 + 1 as hollow points and x^2 + x + 1 as a filled one. Lines join x^2 to x, x^2 + x to both x and x + 1, "
       "and x^2 + 1 to x + 1. Right: three points 1, theta and theta + 1 at the corners of a triangle, with arrows "
       "from 1 to theta, from theta to theta + 1 and from theta + 1 to 1, and the point 0 in the middle without an "
       "arrow.")

COL = "accent"


@figure("a7-nlst-z-residue", size=(FULL, 2.0), panels=2, share=False, ratios=(1.5, 1.0), alt=ALT)
def residue(left, right):
    low = {"x": (0.7, 0.0), "x + 1": (2.9, 0.0)}
    high = dict(zip(QUAD, [(0.0, 1.6), (1.8, 1.6), (3.6, 1.6), (5.4, 1.6)]))
    for q, fs in FACTORS.items():
        for f in fs:
            left.segment(high[q], low[f], color="muted", width=0.5)
    for n, p in low.items():
        left.point(p, n, pos="below", color=COL, r=2.2, size="footnotesize")
    for n, p in high.items():
        left.point(p, n, pos="above", color=COL, r=2.2, hollow=bool(FACTORS[n]), size="footnotesize")
    spots = {}
    for name, deg, pos in (("1", 90, "above"), (r"\theta", 210, "below left"), (r"\theta + 1", 330, "below right")):
        a = math.radians(deg)
        spots[name] = (math.cos(a), math.sin(a))
        right.point(spots[name], name, pos=pos, color=COL, r=2.2, size="footnotesize")
    order = ["1", r"\theta", r"\theta + 1", "1"]
    for s, t in zip(order, order[1:]):
        (x0, y0), (x1, y1) = spots[s], spots[t]
        right.arrow((x0 + 0.1 * (x1 - x0), y0 + 0.1 * (y1 - y0)), (x0 + 0.9 * (x1 - x0), y0 + 0.9 * (y1 - y0)),
                    color="ink", width=0.7)
    right.point((0, 0), "0", pos="right", color=COL, r=2.2, size="footnotesize")
