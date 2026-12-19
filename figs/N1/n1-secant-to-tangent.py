"""N1, Chapter 7, fig:der-secant-to-tangent. Secant lines turning into the tangent line.

The graph of f(x) = x^2/4 + 1/2 and the secant lines through P = (1, f(1)) and Q_h = (1 + h, f(1 + h)) for h = 2, 1
and 1/2. The slope of the secant is the difference quotient 1/2 + h/4, so the slopes are 1, 3/4 and 5/8. The tangent
line at P has the slope f'(1) = 1/2 and is drawn in the accent colour. The program checks the slopes.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, style


def f(x):
    return x * x / 4 + 0.5


def q(h):
    return (F(1 + h) ** 2 / 4 - F(1, 4)) / h


HS = (F(2), F(1), F(1, 2))
assert [q(h) for h in HS] == [1, F(3, 4), F(5, 8)]
assert all(q(h) == F(1, 2) + h / 4 for h in HS)
P = (1.0, f(1.0))
assert P[1] == 0.75


def secant(h):
    m = float(q(h))
    return lambda x: P[1] + m * (x - 1)


@figure("n1-secant-to-tangent", size=(WIDE, 2.4), alt="An upward parabola with a marked point P. Three straight lines go through P and through points further to the right on the curve; the closer the second point is to P, the flatter the line. A coloured line touches the curve at P.")
def secant_to_tangent(c):
    c.axes(-0.6, 3.6, -0.3, 3.4, xticks=[1, 2, 3], yticks=[1, 2, 3])
    c.function(f, -0.6, 3.5, color="ink", width=style.CURVE)
    for h, name in zip(HS, ("Q_2", "Q_1", r"Q_{1/2}")):
        s = secant(h)
        c.function(s, max(-0.5, 1 - P[1] / float(q(h))), 3.45, color="muted", width=style.CONSTR, ymax=3.4)
        x = 1 + float(h)
        if h == 1:
            c.point((x, f(x)))
            c.label((1.86, 1.72), name, pos="above left", size="footnotesize")
        else:
            c.point((x, f(x)), name, pos="right" if h > 1 else "below right", size="footnotesize")
    c.function(lambda x: P[1] + 0.5 * (x - 1), -0.6, 3.5, color="accent", width=style.VECTOR)
    c.point(P, "P", pos="above left")
