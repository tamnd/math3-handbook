"""N10, Chapter 9, fig:hors-opening. The linear horseshoe of def:hors-horseshoe. (a) The square S with the vertical
strips V0 and V1 and the middle strip between them. (b) The image f(S): the strips H0 and H1 inside S and the bend
outside it, and the four boxes Vi n Hj of the points that stay in S one step forward and one step back.

The program checks that f maps the corners of V0 and V1 to the corners of H0 and H1, that the bend lies to the right
of S, and, on a grid of 120 x 120 points, that a point stays in V0 u V1 for one step forward and one back exactly
when it lies in one of the four boxes, with s_{-1} = j and s_0 = i on Vi n Hj.
"""

from n10hors import code, hinv, hmap

from mhb.figlib import FULL, figure, style

for (x, y), (u, v) in [((0, 0), (0, 0)), ((1 / 3, 1), (1, 1 / 3)), ((2 / 3, 0), (1, 1)), ((1, 1), (0, 2 / 3))]:
    q = hmap((x, y))
    assert abs(q[0] - u) < 1e-12 and abs(q[1] - v) < 1e-12
    p = hinv((u, v))
    assert abs(p[0] - x) < 1e-12 and abs(p[1] - y) < 1e-12
for i in range(1, 100):
    for j in range(0, 101):
        q = hmap((1 / 3 + i / 300, j / 100))
        assert q[0] > 1 - 1e-12
for i in range(120):
    for j in range(120):
        p = ((i + 0.5) / 120, (j + 0.5) / 120)
        c = code(p, 1)
        inbox = (p[0] < 1 / 3 or p[0] > 2 / 3) and (p[1] < 1 / 3 or p[1] > 2 / 3)
        assert (c is not None) == inbox
        if c:
            assert c == [0 if p[1] < 0.5 else 1, 0 if p[0] < 0.5 else 1]


def boundary(n=60):
    pts = [(t / n, 0) for t in range(n)] + [(1, t / n) for t in range(n)]
    pts += [(1 - t / n, 1) for t in range(n)] + [(0, 1 - t / n) for t in range(n)]
    return pts


IMAGE = [hmap(p) for p in boundary(180)]
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


ALT = ("Two panels. Left: a square with two shaded vertical strips, its left and right thirds, labelled V0 and V1. "
       "Right: the same square crossed by a shaded horseshoe: a band along the bottom third and a band along the "
       "top third, joined by a half ring outside the square on the right. Four darker boxes at the corners of the "
       "square, where the strips of the two panels meet, are labelled 00, 01, 10 and 11.")


@figure("n10-hors-opening", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(-0.35, 1.5, -0.12, 1.1)
    a.region(rect(0, 1 / 3, 0, 1), k=0.75)
    a.region(rect(2 / 3, 1, 0, 1), k=0.75)
    a.path(SQUARE, color="ink", width=style.VECTOR, closed=True)
    for x in (1 / 3, 2 / 3):
        a.path([(x, 0), (x, 1)], color="muted", width=style.CONSTR)
    a.label((1 / 6, 0.5), "V_0", pos="center")
    a.label((5 / 6, 0.5), "V_1", pos="center")
    a.label((0.5, 0.5), "M", pos="center", color="muted")
    a.label((0, 0), "S", pos="below left", size="footnotesize")
    a.caption = "the strips"
    b.view(-0.3, 1.55, -0.12, 1.1)
    b.region(IMAGE, k=0.82, edge="accent", width=style.VECTOR)
    for x0, x1 in ((0, 1 / 3), (2 / 3, 1)):
        for y0, y1 in ((0, 1 / 3), (2 / 3, 1)):
            b.region(rect(x0, x1, y0, y1), k=0.45, edge="ink", width=style.CONSTR)
            b.label(((x0 + x1) / 2, (y0 + y1) / 2), f"{0 if y0 < 0.5 else 1}{0 if x0 < 0.5 else 1}",
                    pos="center", size="footnotesize")
    b.path(SQUARE, color="ink", width=style.VECTOR, closed=True)
    b.label((-0.03, 1 / 6), "H_0", pos="left", size="footnotesize")
    b.label((-0.03, 5 / 6), "H_1", pos="left", size="footnotesize")
    b.label((1.33, 0.5), "f(M)", pos="center", size="footnotesize", color="accent")
    b.caption = "the image $f(S)$"
