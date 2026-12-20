"""P2, Chapter 3, fig:pest-moments (04-pest-moments.md). The moment map of the gamma model and its inverse.

The gamma law with shape alpha and rate beta has the mean m = alpha/beta and the variance v = alpha/beta^2. The left
panel is a grid in the parameter plane (alpha, beta); the right panel is its image in the plane (m, v). A line of
constant alpha goes to the parabola v = m^2/alpha, and a line of constant beta goes to the line v = m/beta. The inverse
map alpha = m^2/v, beta = m/v is the method of moments. The program checks that the point (alpha, beta) = (2, 1) goes to
(m, v) = (2, 2) and back, and that the map is one to one on the grid.
"""

from mhb.figlib import FULL, figure, style


def fwd(al, be):
    return al / be, al / be ** 2


def inv(m, v):
    return m * m / v, m / v


assert fwd(2, 1) == (2, 2) and inv(2, 2) == (2, 1)
GRID_A = [1, 2, 3, 4]
GRID_B = [1, 1.5, 2, 3]
img = {fwd(a, b) for a in GRID_A for b in GRID_B}
assert len(img) == len(GRID_A) * len(GRID_B)
for a in GRID_A:
    for b in GRID_B:
        aa, bb = inv(*fwd(a, b))
        assert abs(aa - a) < 1e-12 and abs(bb - b) < 1e-12

ALT = ("Two panels. On the left, a square grid of lines in the plane of the shape alpha and the rate beta, with one "
       "point marked at (2, 1). On the right, the image of the grid in the plane of the mean m and the variance v: the "
       "vertical lines become parabolas through the origin, the horizontal lines become straight lines through the "
       "origin, and the marked point goes to (2, 2). Arrows between the panels are labelled with the map and its "
       "inverse.")


@figure("p2-pest-moments", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def moments(a, b):
    a.axes(0, 4.6, 0, 3.4, xlabel=r"\alpha", ylabel=r"\beta", xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.3)
    for al in GRID_A:
        a.segment((al, 0.8), (al, 3.2), color="accent", width=style.VECTOR)
    for be in GRID_B:
        a.segment((0.7, be), (4.3, be), color="muted", width=style.VECTOR)
    a.point((2, 1), r"(2, 1)", pos="below right")
    b.axes(0, 5.2, 0, 5.2, xlabel="m", ylabel="v", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4, 5], over=0.3)
    for al in GRID_A:   # alpha fixed, beta from 0.8 to 3.2: the parabola v = m^2/alpha
        b.curve([fwd(al, 0.8 + 2.4 * t / 60) for t in range(61) if fwd(al, 0.8 + 2.4 * t / 60)[1] <= 5.2],
                color="accent", width=style.VECTOR)
    for be in GRID_B:   # beta fixed: the line v = m/beta
        pts = [fwd(0.7 + 3.6 * t / 60, be) for t in range(61)]
        b.curve([p for p in pts if p[0] <= 5.2 and p[1] <= 5.2], color="muted", width=style.VECTOR)
    b.point((2, 2), r"(2, 2)", pos="above left")
    b.label((5.2, 0.4), r"m = \alpha/\beta,\ v = \alpha/\beta^2", pos="left", size="scriptsize")
    b.label((0.3, 4.8), r"\alpha = m^2/v,\ \beta = m/v", pos="right", size="scriptsize")
