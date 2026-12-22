"""G13, Chapter 4, fig:fpr-nonreduced-intersection. The conic y = x^2 and the lines y = 1, y = 0 and y = -1."""

from mhb.figlib import FULL, figure, tint

RINGS = {1: r"\mathbb{R} \times \mathbb{R}", 0: r"\mathbb{R}[x]/(x^2)", -1: r"\mathbb{C}"}
R = 1.5
assert all(sum(x * x == c for x in (-1, 0, 1)) == n for c, n in ((1, 2), (0, 1), (-1, 0)))

ALT = ("Three pictures of the parabola y = x^2 with a horizontal line. The line y = 1 meets the parabola in two points. The line "
       "y = 0 is the tangent line at the vertex, and a disc around the vertex stands for the double point. The line y = -1 is below "
       "the parabola and does not meet it. Under the pictures are the rings of the intersections: R x R, R[x]/(x^2) and C.")


@figure("g13-fpr-nonreduced-intersection", size=(FULL, 2.3), panels=3, alt=ALT)
def intersection(*canvases):
    for w, c in zip(canvases, (1, 0, -1)):
        if c == 0:
            w.circle((0, 0), 0.17, color="accent", width=0.6, fill=tint("accent", 0.75))
        w.segment((-1.75, c), (1.75, c), color="ink", width=0.9)
        w.curve([(R * k / 40, (R * k / 40) ** 2) for k in range(-40, 41)], width=1.2)
        for x in (-1, 0, 1):
            if x * x == c:
                w.point((x, c), color="ink", r=2.0)
        w.label((0, 2.55), f"y = {c}", pos="center", size="footnotesize")
        w.label((0, -1.6), RINGS[c], pos="center", size="footnotesize")
