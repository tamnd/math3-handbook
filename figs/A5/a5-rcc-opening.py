"""A5, Chapter 3, fig:rcc-opening. The three problems of the Greeks.

Left: a cube of edge 1 and a cube of edge 2^(1/3), of volume 2. Middle: an angle of 60 degrees and its third. Right: a
circle of radius 1 and a square of side sqrt(pi), of the same area. The program checks the volume and the areas.
"""

import math

from mhb.figlib import figure, tint

E = 2 ** (1 / 3)
assert abs(E ** 3 - 2) < 1e-12
S = math.sqrt(math.pi)
assert abs(S * S - math.pi * 1 ** 2) < 1e-12
D = (0.38, 0.28)  # the oblique depth direction of a unit edge

ALT = ("Three panels. Left: two cubes drawn in oblique view, one of edge 1 and a larger shaded one of edge the cube "
       "root of 2. Middle: two rays from a vertex making an angle of 60 degrees, with a shaded ray at 20 degrees "
       "inside it. Right: a circle of radius 1 and, beside it, a shaded square of side root pi with the same area.")


def cube(c, x0, s, shade):
    """A cube of edge s with its front lower left corner at (x0, 0)."""
    dx, dy = D[0] * s, D[1] * s
    front = [(x0, 0), (x0 + s, 0), (x0 + s, s), (x0, s)]
    top = [(x0, s), (x0 + s, s), (x0 + s + dx, s + dy), (x0 + dx, s + dy)]
    side = [(x0 + s, 0), (x0 + s + dx, dy), (x0 + s + dx, s + dy), (x0 + s, s)]
    for face, k in ((front, 0.85), (top, 0.7), (side, 0.78)):
        c.polygon(face, color="accent" if shade else "ink", width=0.6, fill=tint("accent", k) if shade else "white")


@figure("a5-rcc-opening", size=(5.3, 1.8), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    cube(a, 0, 1, False)
    cube(a, 1.75, E, True)
    a.label((0.5, 0), "1", pos="below", size="footnotesize")
    a.label((1.75 + E / 2, 0), r"\sqrt[3]{2}", pos="below", size="footnotesize")

    t60, t20 = math.radians(60), math.radians(20)
    b.segment((0, 0), (1.6, 0), color="ink", width=0.8)
    b.segment((0, 0), (1.6 * math.cos(t60), 1.6 * math.sin(t60)), color="ink", width=0.8)
    b.segment((0, 0), (1.6 * math.cos(t20), 1.6 * math.sin(t20)), color="accent", width=1.0)
    b.arc((0, 0), 0.5, 0, 60, color="ink", width=0.5)
    b.arc((0, 0), 0.85, 0, 20, color="accent", width=0.7)
    b.label((0.5 * math.cos(math.radians(40)), 0.5 * math.sin(math.radians(40))), r"60^\circ", pos="above right",
            size="footnotesize")
    b.label((0.85 * math.cos(math.radians(10)), 0.85 * math.sin(math.radians(10))), r"20^\circ", pos="right",
            color="accent", size="footnotesize")
    b.view(-0.2, 1.9, -0.25, 1.5)

    c.circle((0, 0), 1, color="ink", width=0.8)
    c.segment((0, 0), (1, 0), color="muted", width=0.5)
    c.label((0.5, 0), "1", pos="above", size="footnotesize")
    x0 = 1.45
    c.polygon([(x0, -S / 2), (x0 + S, -S / 2), (x0 + S, S / 2), (x0, S / 2)], color="accent", width=0.8,
              fill=tint("accent", 0.85))
    c.label((x0 + S / 2, -S / 2), r"\sqrt{\pi}", pos="below", size="footnotesize")
