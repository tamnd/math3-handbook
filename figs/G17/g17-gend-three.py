"""G17, Chapter 5, fig:gend-three.

Left: a finite set K and three infinite components C, C', C'' around it. Right: the set gK lies in C. Of the three
components around gK one contains K, and the other two, D_1 and D_2, lie in C.
"""

import math

from mhb.figlib import FULL, figure, tint

R = 0.42       # the radius of K and gK
AT = 2.35      # the distance from K to gK
OPEN = 21      # half of the angle of a component


def on(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


def part(canvas, c, deg, color, k, r1=2.6):
    """A component that begins at the disc around c and goes to infinity in the direction deg."""
    inner = [on(c, R + 0.07, deg + s * 38) for s in (-1, -0.5, 0, 0.5, 1)]
    canvas.path(inner + [on(c, r1, deg + OPEN), on(c, r1, deg - OPEN)], color=None, closed=True, fill=tint(color, k))
    for s in (-1, 1):
        canvas.path([on(c, R + 0.07, deg + s * 38), on(c, r1, deg + s * OPEN)], color=color, width=0.9)


def disc(canvas, c, name):
    canvas.circle(c, R, color="ink", width=1.0, fill=tint("ink", 0.8))
    canvas.label(c, name, pos="center")


ALT = ("Left: a disc K with three wedges that go outwards, C to the right and two others to the left. Right: the same disc "
       "K with its two wedges on the left. To its right a band leads to a second disc gK, and from gK two coloured wedges "
       "D1 and D2 go outwards. A dashed curve around the band, gK, D1 and D2 has the name C.")


@figure("g17-gend-three", size=(FULL, 2.3), panels=2, share=True, ratios=(0.42, 0.58), alt=ALT)
def three(a, b):
    o, g = (0.0, 0.0), (AT, 0.0)
    a.view(-2.0, 2.75, -2.45, 2.45)
    b.view(-2.0, 4.85, -2.45, 2.45)
    for canvas in (a, b):
        for deg, name in ((120, "C'"), (240, "C''")):
            part(canvas, o, deg, "ink", 0.9)
            canvas.label(on(o, 1.75, deg), name, pos="center")
    part(a, o, 0, "ink", 0.9)
    a.label((1.75, 0), "C", pos="center")
    disc(a, o, "K")
    # the piece of C between K and gK, and the two components around gK that do not contain K
    h = (R + 0.07) * math.sin(math.radians(38))
    x = (R + 0.07) * math.cos(math.radians(38))
    b.path([(x, -h), (AT - x, -h), (AT - x, h), (x, h)], color=None, closed=True, fill=tint("ink", 0.9))
    for s in (-1, 1):
        b.path([(x, s * h), (AT - x, s * h)], color="ink", width=0.9)
    for deg, name in ((52, "D_1"), (-52, "D_2")):
        part(b, g, deg, "accent", 0.8)
        b.label(on(g, 1.75, deg), name, pos="center")
    disc(b, o, "K")
    disc(b, g, "gK")
    edge = [(4.75, -2.4), (2.15, -2.4), (1.75, -1.0), (0.85, -0.62), (0.62, 0), (0.85, 0.62), (1.75, 1.0), (2.15, 2.4),
            (4.75, 2.4)]
    b.path(edge, color="muted", width=0.8, dash="dashed", smooth=True)
    b.label((1.42, 0.98), "C", pos="above left", color="muted", gap=1)
