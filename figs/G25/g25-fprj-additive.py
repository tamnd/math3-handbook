"""G25, Chapter 4, fig:fprj-additive. The construction of [x + y] from [x], [y] and [a].

A vector a.alpha + x.beta + y.gamma is drawn at the weighted mean of the corners A, X, Y with the weights alpha.wa,
beta.wx, gamma.wy, a projective picture of the plane. The program checks that [x + y + a] is on the lines through
[x + a] and [y] and through [y + a] and [x], and that [x + y] is on the line from [a] through [x + y + a].
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

A, X, Y = (F(0), F(3)), (F(-2), F(0)), (F(2), F(0))
W = (F(1), F(3, 2), F(4, 5))  # the weights of a, x and y


def pt(al, be, ga):
    s = al * W[0] + be * W[1] + ga * W[2]
    return tuple((al * W[0] * A[i] + be * W[1] * X[i] + ga * W[2] * Y[i]) / s for i in range(2))


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


XA, YA, S, XY = pt(1, 1, 0), pt(1, 0, 1), pt(1, 1, 1), pt(0, 1, 1)
assert det(XA, Y, S) == 0 and det(YA, X, S) == 0 and det(A, S, XY) == 0 and det(X, Y, XY) == 0


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("A triangle with the corners [a] at the top, [x] at the left and [y] at the right. The points [x + a] and "
       "[y + a] are on the two upper sides. The lines from [x + a] to [y] and from [y + a] to [x] meet in [x + y + a]. "
       "The coloured line from [a] through this point meets the base in [x + y].")


@figure("g25-fprj-additive", size=(FULL * 0.62, 2.7), alt=ALT)
def plot(a):
    a.polygon([f(A), f(X), f(Y)], width=1.0)
    a.segment(f(XA), f(Y), color="muted", width=0.8)
    a.segment(f(YA), f(X), color="muted", width=0.8)
    a.segment(f(A), f(XY), color="accent", width=1.4)
    a.point(f(A), "[a]", pos="above", r=2.2)
    a.point(f(X), "[x]", pos="below left", r=2.2)
    a.point(f(Y), "[y]", pos="below right", r=2.2)
    a.point(f(XA), "[x + a]", pos="left", r=2.2)
    a.point(f(YA), "[y + a]", pos="right", r=2.2)
    a.point(f(S), "[x + y + a]", pos="right", r=2.2, halo=True)
    a.point(f(XY), "[x + y]", pos="below", r=2.4, color="accent")
