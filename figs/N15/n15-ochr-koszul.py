"""N15, Chapter 9, fig:ochr-koszul. Monomials z^i w^j and the numbers of the Koszul complex in degree m."""

from mhb.figlib import FULL, figure

M, SIZE = 3, 4
COUNT = [("\\mathcal{O}_2", M - 1), ("\\mathcal{O}_2^2", 2 * M), ("\\mathcal{O}_2", M + 1)]
assert COUNT[0][1] - COUNT[1][1] + COUNT[2][1] == 0
# the same numbers by a count of monomials
deg = lambda d: len([(i, d - i) for i in range(d + 1)]) if d >= 0 else 0
assert [n for _, n in COUNT] == [deg(M - 2), 2 * deg(M - 1), deg(M)]

ALT = ("Two panels. On the left, a grid of points, one for each monomial. A shaded region with a solid border covers "
       "the columns from 1 on, another one the rows from 1 on, and they overlap. Only the corner point lies outside. "
       "On the right, three columns of points with 2, 6 and 4 points, and arrows between the names below them.")


@figure("n15-ochr-koszul", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.3), alt=ALT)
def draw(a, b):
    a.view(-0.9, SIZE + 0.7, -0.9, SIZE + 0.7)
    top = SIZE + 0.45
    a.polygon([(0.55, -0.4), (top, -0.4), (top, top), (0.55, top)], fill="accent", opacity=0.22)
    a.polygon([(-0.4, 0.55), (top, 0.55), (top, top), (-0.4, top)], fill="muted", opacity=0.28)
    for i in range(SIZE + 1):
        for j in range(SIZE + 1):
            a.point((i, j), color="ink", r=1.5)
    a.label((0, 0), "1", pos="above", size="footnotesize", gap=3)
    a.label((1, 0), "z", pos="above", size="footnotesize", gap=3)
    a.label((0, 1), "w", pos="above", size="footnotesize", gap=3)
    b.view(-0.8, 6.8, -1.6, 6.2)
    for k, (name, n) in enumerate(COUNT):
        x = 3.0 * k
        for j in range(n):
            b.point((x, j * 0.85), color="accent", r=2.6)
        b.label((x, (n - 1) * 0.85), str(n), pos="above", size="footnotesize", gap=5)
        b.label((x, -1.05), name, pos="center")
        if k < 2:
            b.arrow((x + 0.75, -1.05), (x + 2.25, -1.05), color="ink", width=0.7)
    a.caption = "monomials"
    b.caption = "numbers in degree 3"
