"""A10, Chapter 12, fig:dcat-roof. The composite of two roofs."""

from mhb.figlib import FULL, figure

ALT = ("A triangle of six objects. In the lowest row are A, B and C. Above them, between A and B, is W, and between B and C "
       "is W prime. At the top is V. Colored arrows labeled s, t and s prime go down to the left, from W to A, from W prime "
       "to B and from V to W. Black arrows labeled f, g and f prime go down to the right, from W to B, from W prime to C "
       "and from V to W prime.")
P = {"A": (0, 0), "B": (4, 0), "C": (8, 0), "W": (2, 1.35), "W'": (6, 1.35), "V": (4, 2.7)}
LEFT = (("W", "A", "s"), ("W'", "B", "t"), ("V", "W", "s'"))
RIGHT = (("W", "B", "f"), ("W'", "C", "g"), ("V", "W'", "f'"))


@figure("a10-dcat-roof", size=(0.8 * FULL, 2.0), alt=ALT)
def roof(c):
    for name, p in P.items():
        c.label(p, name, pos="center")
    for arrows, color, side in ((LEFT, "accent", -1), (RIGHT, "ink", 1)):
        for a, b, name in arrows:
            (x0, y0), (x1, y1) = P[a], P[b]
            c.arrow((x0 + 0.17 * (x1 - x0), y0 + 0.17 * (y1 - y0)), (x0 + 0.83 * (x1 - x0), y0 + 0.83 * (y1 - y0)),
                    color=color, width=1.1)
            c.label(((x0 + x1) / 2 + 0.12 * side, (y0 + y1) / 2 + 0.14), name, pos="above right" if side > 0 else "above left",
                    color=color, size="small", gap=1)
