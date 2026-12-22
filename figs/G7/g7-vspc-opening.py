"""G7, Chapter 12, fig:vspc-opening. Two copies of the line, glued outside the origins by s = 1/t and by s = t.

Above are the two pages with six pairs of points that are glued. Below is the result. On the left the point t of P^1 is
drawn on a circle by the projection from its top point, so the origin of the second page is the top. The program checks
that both pages give the same point of the circle.
"""

from mhb.figlib import FULL, figure

T = (-2.0, -1.0, -0.5, 0.5, 1.0, 2.0)
R, CY, Y1, Y2, L = 0.75, -1.35, 1.75, 0.75, 2.4
first = lambda t: (2 * t / (1 + t * t), (t * t - 1) / (1 + t * t))
second = lambda s: (2 * s / (1 + s * s), (1 - s * s) / (1 + s * s))
for t in T:
    assert max(abs(a - b) for a, b in zip(first(t), second(1 / t))) < 1e-12

ALT = ("Two pictures. In each one there are two horizontal lines above, with the coordinates t and s, and thin lines join the "
       "points that are glued. On the left, with s = 1/t, the thin lines cross, and the result below is a circle with o_1 at "
       "the bottom and o_2 at the top. On the right, with s = t, the thin lines are vertical, and the result below is a line "
       "with two points o_1 and o_2 at the place of the origin.")


@figure("g7-vspc-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    for c, glue, rule in ((a, lambda t: 1 / t, "s = 1/t"), (b, lambda t: t, "s = t")):
        c.view(-3.5, 2.8, -2.45, 2.1)
        for t in T:
            c.segment((t, Y1), (glue(t), Y2), color="muted", width=0.5)
        for y, name, o, side in ((Y1, "t", "o_1", "above"), (Y2, "s", "o_2", "below")):
            c.segment((-L, y), (L, y), color="accent", width=1.0)
            c.label((L, y), name, pos="right", size="footnotesize")
            c.points([(t, y) for t in T], color="ink", r=1.1)
            c.point((0, y), o, pos=side, color="ink", hollow=False, size="footnotesize")
        c.label((-L, (Y1 + Y2) / 2), rule, pos="left", size="footnotesize")
        c.arrow((0, 0.1), (0, -0.35), color="ink", width=0.7)
    put = lambda p: (R * p[0], CY + R * p[1])
    a.circle((0, CY), R, color="accent", width=1.2)
    a.points([put(first(t)) for t in T], color="ink", r=1.1)
    a.point(put(first(0)), "o_1", pos="below", color="ink", size="footnotesize")
    a.point(put(second(0)), "o_2", pos="above right", color="ink", size="footnotesize")
    a.label((R, CY), r"\mathbb{P}^1", pos="right", size="footnotesize")
    b.segment((-L, CY), (-0.12, CY), color="accent", width=1.2)
    b.segment((0.12, CY), (L, CY), color="accent", width=1.2)
    b.points([(t, CY) for t in T], color="ink", r=1.1)
    b.point((0, CY + 0.13), "o_1", pos="above", color="ink", size="footnotesize")
    b.point((0, CY - 0.13), "o_2", pos="below", color="ink", size="footnotesize")
