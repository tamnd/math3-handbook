"""N1, Chapter 11, fig:ftc-antiderivative-family. The antiderivatives of one function are vertical shifts of each other.

The curves y = F(x) + C with F(x) = x^3/3 - x and C = -1, -0.5, 0, 0.5, 1 on [-2, 2]. All five have the derivative
f(x) = x^2 - 1. At x = 1.5 each curve has a short tangent segment, and the five segments are parallel, with the slope
f(1.5) = 1.25. The program checks that the slope of each segment is the derivative, and that two curves differ by
the constant C at sample points, with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style

CS = [-1, -0.5, 0, 0.5, 1]
X0 = 1.5


def F(x):
    return x ** 3 / 3 - x


def Ffr(x):
    return x ** 3 / 3 - x


x0 = Fr(3, 2)
assert x0 * x0 - 1 == Fr(5, 4)
for k in range(1, 20):
    h = Fr(1, 100 * k)
    q = (Ffr(x0 + h) - Ffr(x0 - h)) / (2 * h)
    assert q - Fr(5, 4) == h * h / 3
for t in (Fr(-2), Fr(-1, 3), Fr(7, 5)):
    assert (Ffr(t) + Fr(1, 2)) - (Ffr(t) - 1) == Fr(3, 2)


@figure("n1-antiderivative-family", size=(WIDE, 2.3), aspect="auto", alt="Five copies of one cubic curve, shifted up and down. Over the point x = 1.5 each curve has a short tangent segment, and the five segments are parallel.")
def family(c):
    c.axes(-2.9, 2.3, -2.1, 2.0, xlabel="x", ylabel="y", xticks=[-1, 1, X0], xticklabels=[r"$-1$", r"$1$", r"$x_0$"], yticks=[], origin=(-2.9, -2.1))
    for C in CS:
        c.function(lambda x, C=C: F(x) + C, -2.0, 2.0, color="accent" if C == 0 else "grey")
        y0, d = F(X0) + C, 0.35
        c.segment((X0 - d, y0 - 1.25 * d), (X0 + d, y0 + 1.25 * d), color="ink", width=style.CTRL)
        c.point((X0, y0), r=1.4)
    c.segment((X0, -2.0), (X0, 2.0), color="muted", width=style.CONSTR, dash="dotted")
    c.label((-1.9, F(-1.9) + 1), r"F + 1", pos="left", size="footnotesize")
    c.label((-1.9, F(-1.9) - 1), r"F - 1", pos="left", size="footnotesize")
    c.label((-1.9, F(-1.9)), r"F", pos="left", size="footnotesize")
