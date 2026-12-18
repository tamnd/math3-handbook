"""C4, Chapter 2, fig:cvxf-max-affine. The maximum of five affine functions on R.

The pieces are -2x - 3, -x - 1, 1/2, x - 1 and 2x - 4, drawn as thin lines on [-4, 4.5]; their maximum is the thick
broken line. The program finds the corners, where the active piece changes, in exact arithmetic and checks that they
are (-2, 1), (-3/2, 1/2), (3/2, 1/2) and (3, 2), and that each piece is the maximum on its own interval."""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

PIECES = [(-2, -3), (-1, -1), (0, Fr(1, 2)), (1, -1), (2, -4)]   # (slope, intercept), slopes increasing


def m(x):
    return max(a * x + b for a, b in PIECES)


CORNERS = []
for (a1, b1), (a2, b2) in zip(PIECES, PIECES[1:]):
    x = Fr(b1 - b2, a2 - a1)
    CORNERS.append((x, a1 * x + b1))
    assert m(x) == a1 * x + b1
assert CORNERS == [(-2, 1), (Fr(-3, 2), Fr(1, 2)), (Fr(3, 2), Fr(1, 2)), (3, 2)]
X0, X1 = -4.0, 4.5
assert m(X0) == -2 * X0 - 3 and m(X1) == 2 * X1 - 4

ALT = ("Five thin straight lines with the slopes -2, -1, 0, 1 and 2, and a thick broken line on top of them, their "
       "maximum. It falls with slope -2, then -1, is flat at height one half between -3/2 and 3/2, and rises with "
       "slope 1 and then 2. Dots mark its four corners.")


@figure("c4-cvxf-max-affine", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def max_affine(c):
    c.view(X0 - 0.2, X1 + 0.5, -1.6, 5.4)
    c.axes(X0, X1, -1.3, 5.0, xlabel="x", ylabel="", xticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[1, 2, 3, 4])
    for a, b in PIECES:
        c.line((0, float(b)), (1, float(a + b)), color="muted", width=0.5)
    pts = [(X0, float(m(X0)))] + [(float(x), float(y)) for x, y in CORNERS] + [(X1, float(m(X1)))]
    c.curve(pts)
    for x, y in CORNERS:
        c.point((float(x), float(y)), color="accent")
