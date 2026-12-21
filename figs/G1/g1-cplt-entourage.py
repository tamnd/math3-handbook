"""G1, Chapter 11, fig:cplt-entourage. Entourages of the metric uniform structure of R, in the square X x X.

Panel (a): the band U = {(x, y) : |x - y| < eps} around the diagonal, with eps = 0.3, and the vertical slice
U[x] = (x - eps, x + eps) through x = 0.55, drawn as a thick segment. Panel (b): the same band U, and inside it
the band V of half the width, so that V o V lies in U; a pair (x, z) in U is reached from (x, y) and (y, z) in V.
The program checks that the slice has length 2 eps and that the chosen pairs lie in the bands.
"""

from mhb.figlib import FULL, figure

EPS = 0.3
X = 0.55
SLICE = (X - EPS, X + EPS)
assert abs((SLICE[1] - SLICE[0]) - 2 * EPS) < 1e-12
XA, YA, ZA = 0.25, 0.38, 0.51
assert abs(XA - YA) < EPS / 2 and abs(YA - ZA) < EPS / 2 and abs(XA - ZA) < EPS


def band(e):
    """The part of the band |x - y| < e inside the unit square, as a polygon."""
    return [(0, 0), (e, 0), (1, 1 - e), (1, 1), (1 - e, 1), (0, e)]


ALT = ("Two panels, each a unit square with its diagonal. Left: a shaded band of width epsilon on each side of the "
       "diagonal, labelled U, and a thick vertical segment through a point x on the bottom edge, the part of the "
       "vertical line at x inside the band, labelled U[x]. Right: the same band U lightly shaded, with a narrower "
       "band V of half the width darker inside it, and three points (x, y), (y, z) in V and (x, z) in U.")


def square(c):
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6, closed=True)
    c.segment((0, 0), (1, 1), color="muted", width=0.6)
    c.label((1, 0), "X", pos="below", size="scriptsize")
    c.label((0, 1), "X", pos="left", size="scriptsize")
    c.view(-0.12, 1.12, -0.15, 1.08)


@figure("g1-cplt-entourage", size=(FULL * 0.8, 2.2), panels=2, share=False, alt=ALT)
def entourage(a, b):
    a.region(band(EPS), color="accent", k=0.8, edge="accent", width=0.5)
    square(a)
    a.segment((X, 0), (X, SLICE[0]), color="muted", width=0.5, dash="dotted")
    a.segment((X, SLICE[0]), (X, SLICE[1]), color="accent", width=2.0)
    a.label((X, 0), "x", pos="below", size="scriptsize")
    a.label((X, SLICE[1]), "U[x]", pos="above left", size="scriptsize", color="accent")
    a.label((0.85, 0.62), "U", pos="center", size="footnotesize", color="accent")
    a.label((0.82, 0.86), r"\Delta_X", pos="left", size="scriptsize", color="muted")
    b.region(band(EPS), color="accent", k=0.9)
    b.region(band(EPS / 2), color="accent", k=0.65, edge="accent", width=0.5)
    square(b)
    for q, lab, pos in [((XA, YA), "(x,y)", "above left"), ((YA, ZA), "(y,z)", "right"), ((XA, ZA), "(x,z)", "left")]:
        b.point(q, r=1.5, color="ink")
        b.label(q, lab, pos=pos, size="tiny", halo=lab == "(y,z)")
    b.label((0.85, 0.62), "U", pos="center", size="footnotesize", color="accent")
    b.label((0.62, 0.62), "V", pos="right", size="footnotesize", color="accent")
