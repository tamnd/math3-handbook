"""N13, Chapter 11, fig:hrs-circle. The 12 integer points on |k| = 5, one sum m = (7, 1), and the pairs with the sum 0."""

import math

from mhb.figlib import FULL, figure

L = [(x, y) for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y == 25]
assert len(L) == 12
M = (7, 1)
pairs = [(k, (M[0] - k[0], M[1] - k[1])) for k in L if (M[0] - k[0], M[1] - k[1]) in L]
assert sorted(pairs) == [((3, 4), (4, -3)), ((4, -3), (3, 4))]
common = [k for k in L if (k[0] - M[0]) ** 2 + (k[1] - M[1]) ** 2 == 25]
assert sorted(common) == [(3, 4), (4, -3)]
CHORDS = sorted({tuple(sorted((k, (-k[0], -k[1])))) for k in L})
assert len(CHORDS) == 6

ALT = ("Left: a circle around 0 with 12 points on it, and a dashed circle of the same size around the point m = (7, 1). They meet "
       "at the points (3, 4) and (4, -3), and these two points form a parallelogram with 0 and m. Right: the same 12 points, "
       "joined in opposite pairs by six lines through the center.")


@figure("n13-hrs-circle", size=(FULL * 0.95, 2.1), panels=2, share=True, ratios=(1.6, 1.0), alt=ALT)
def circle(a, b):
    a.view(-5.6, 12.3, -5.6, 6.3)
    a.circle((0, 0), 5, color="accent", width=1.0)
    a.circle(M, 5, color="muted", width=0.8, dash="dashed")
    for k in ((3, 4), (4, -3)):
        a.segment((0, 0), k, color="ink", width=0.6)
        a.segment(k, M, color="ink", width=0.6)
    a.points(L, color="accent", r=1.7)
    a.point(M)
    a.label(M, "m", pos="right", size="footnotesize", gap=4)
    a.point((0, 0))
    a.label((0, 0), "0", pos="left", size="footnotesize", gap=4)
    a.label((2.0, 5.75), "(3, 4)", pos="center", size="footnotesize")
    a.label((6.1, -4.9), "(4, -3)", pos="center", size="footnotesize")
    a.caption = "$m = (7, 1)$"
    b.view(-5.6, 5.6, -5.6, 6.3)
    b.circle((0, 0), 5, color="accent", width=1.0)
    for p, q in CHORDS:
        b.segment(p, q, color="ink", width=0.6)
    b.points(L, color="accent", r=1.7)
    b.caption = "$m = 0$"
