"""N1, Chapter 8, fig:mvt-lhopital. Two functions that tend to 0, and their quotients.

(a) f(x) = sqrt(1 + x) - 1 and g(x) = x on [-0.8, 1.5], with the dashed line x/2. (b) The quotient
f(x)/g(x) = 1/(1 + sqrt(1 + x)), with a hollow point at x = 0, and f'(x)/g'(x) = 1/(2 sqrt(1 + x)); both tend to 1/2.
The program checks the identity of the quotient and the limits.
"""

from math import sqrt

from mhb.figlib import FULL, figure, style


def f(x):
    return sqrt(1 + x) - 1


def q(x):
    return 1 / (1 + sqrt(1 + x))


def dq(x):
    return 1 / (2 * sqrt(1 + x))


X0, X1 = -0.8, 1.5
for k in range(1, 50):
    x = X0 + (X1 - X0) * k / 50
    if abs(x) > 1e-9:
        assert abs(f(x) / x - q(x)) < 1e-12
assert abs(q(1e-8) - 0.5) < 1e-8 and abs(dq(1e-8) - 0.5) < 1e-8
assert all(f(x) <= x / 2 for x in (X0, -0.4, 0.3, X1))


@figure("n1-lhopital", size=(FULL, 2.3), panels=2, cols=2, share=False, aspect="auto", alt="Left, a straight line g of slope 1 through the origin and a slowly bending curve f that also passes through the origin. Near the origin the curve f is close to a dashed line of slope one half. Right, two falling curves that meet at height one half above x = 0; one of them has a hollow point there.")
def lhopital(a, b):
    a.axes(-0.9, 1.6, -0.9, 1.6, xticks=[1], yticks=[1], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.function(lambda x: x, X0, X1, color="muted", width=style.VECTOR)
    a.function(lambda x: x / 2, X0, X1, color="muted", width=style.CONSTR, dash="dashed")
    a.function(f, X0, X1, color="ink", width=style.CURVE)
    a.label((1.5, 1.5), "g", pos="left", size="footnotesize")
    a.label((1.5, f(1.5)), "f", pos="below", size="footnotesize")
    b.axes(-0.9, 1.6, 0, 1.25, xticks=[1], yticks=[1])
    b.segment((-0.9, 0.5), (1.6, 0.5), color="muted", width=style.CONSTR, dash="dotted")
    b.function(q, X0, X1, color="ink", width=style.CURVE)
    b.function(dq, X0, X1, color="accent", width=style.VECTOR)
    b.point((0, 0.5), hollow=True, r=1.8)
    b.label((-0.9, 0.5), r"\tfrac12", pos="left", size="footnotesize")
    b.label((X1, q(X1)), "f/g", pos="above", size="footnotesize")
    b.label((X1, dq(X1)), "f'/g'", pos="below", size="footnotesize", color="accent")
    a.caption = r"$f$ and $g$"
    b.caption = r"$f/g$ and $f'/g'$"
