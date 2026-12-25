"""G13, Chapter 4, fig:fpr-square-map. The fibres of x -> x^2 over the points -1, 0 and 1 of the real line."""

from mhb.figlib import FULL, figure, tint

A = 2.7                                      # the unit of the direction of a
LOW, TOP = -2.35, 2.0
assert [sorted({x for x in range(-3, 4) if x * x == a}) for a in (-1, 0, 1)] == [[], [0], [-1, 1]]

ALT = ("A parabola that opens to the right, above a horizontal line with the points a = -1, 0 and 1. Over -1 the parabola has no "
       "point, and one point with the residue field C is drawn as an open dot. Over 0 is the vertex of the parabola, with a disc "
       "around it for the double point. Over 1 are two points of the parabola. The rings of the three fibres are at the top.")


@figure("g13-fpr-square-map", size=(FULL, 2.8), alt=ALT)
def square_map(c):
    for a in (-1, 0, 1):
        c.segment((A * a, LOW), (A * a, TOP), color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), 0.27, color="accent", width=0.6, fill=tint("accent", 0.75))
    n = 60
    c.curve([(A * (1.35 * k / n) ** 2, 1.35 * k / n) for k in range(-n, n + 1)], width=1.2)
    c.point((0, 0), color="ink", r=2.0)
    for x in (-1, 1):
        c.point((A, x), color="ink", r=2.0)
        c.label((A, x), f"x = {x}", pos="above left" if x > 0 else "below left", size="footnotesize", gap=4)
    c.point((-A, 0), color="ink", hollow=True, r=3.4)
    c.label((-A, 0), "(x^2 + 1)", pos="left", size="footnotesize", gap=7)
    c.segment((-1.75 * A, LOW), (1.9 * A, LOW), color="ink", width=1.0)
    for a in (-1, 0, 1):
        c.point((A * a, LOW), color="ink", r=2.0)
        c.label((A * a, LOW), f"a = {a}", pos="below", size="footnotesize", gap=6)
    c.label((-A, TOP), r"\mathbb{C}", pos="above", size="footnotesize", gap=4)
    c.label((0, TOP), r"\mathbb{R}[x]/(x^2)", pos="above", size="footnotesize", gap=4)
    c.label((A, TOP), r"\mathbb{R} \times \mathbb{R}", pos="above", size="footnotesize", gap=4)
