"""N15, Chapter 10, fig:stei-punctured. The exponents of the Laurent monomials and the quarter that gives H^1."""

from mhb.figlib import figure

N = 4
GRID = [(i, j) for i in range(-N, N + 1) for j in range(-N, N + 1)]
LEFT = [(i, j) for i, j in GRID if j < 0 and i < 0]
assert LEFT == [(i, j) for i in range(-N, 0) for j in range(-N, 0)]

ALT = ("A square grid of dots around the origin with two axes i and j. The upper half has one shade and the name U, the "
       "right half has another shade and the name V, and both overlap in the upper right quarter. In the lower left "
       "quarter, without the axes, the dots are filled. All other dots are small rings.")


@figure("n15-stei-punctured", size=(3.1, 2.9), alt=ALT)
def draw(a):
    e = N + 0.5
    a.view(-e - 0.5, e + 1.0, -e - 0.2, e + 0.9)
    a.path([(-e, -0.5), (e, -0.5), (e, e), (-e, e)], closed=True, color="accent", fill="accent", opacity=0.16, width=0.5)
    a.path([(-0.5, -e), (e, -e), (e, e), (-0.5, e)], closed=True, color="ink", fill="ink", opacity=0.10, width=0.5)
    a.path([(-e, 0), (e + 0.5, 0)], width=0.5, color="muted", arrow="->")
    a.path([(0, -e), (0, e + 0.5)], width=0.5, color="muted", arrow="->")
    a.label((e + 0.5, 0), "i", pos="right", gap=2)
    a.label((0, e + 0.5), "j", pos="right", gap=3)
    for p in GRID:
        if p in LEFT:
            a.point(p, color="accent", r=2.6)
        else:
            a.point(p, color="muted", hollow=True, r=1.5)
    a.label((-2.5, 2.5), "U", pos="center")
    a.label((2.5, -2.5), "V", pos="center")
