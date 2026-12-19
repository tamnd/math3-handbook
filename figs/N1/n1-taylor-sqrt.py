"""N1, Chapter 9, fig:tay-sqrt. The function sqrt(1 + x) and its Taylor polynomials T_1, T_2, T_3 at 0.

The graph on [-1, 3] in ink, with the polynomials 1 + x/2, 1 + x/2 - x^2/8 and 1 + x/2 - x^2/8 + x^3/16 in the
accent. The program checks the bound of the error of T_2 at 0.1 and the sign of the remainders.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style

X0, X1, Y0, Y1 = -1, 3, -0.3, 3.2
COEF = (1, 1 / 2, -1 / 8, 1 / 16)


def f(x):
    return sqrt(1 + x)


def taylor(n):
    return lambda x: sum(c * x**k for k, c in enumerate(COEF[: n + 1]))


assert abs(taylor(2)(0.1) - 1.04875) < 1e-12
assert 0 < f(0.1) - taylor(2)(0.1) <= 6.25e-5
assert all(f(x) <= taylor(1)(x) for x in (-0.9, -0.5, 0.5, 2, 3))
assert all(Y0 <= taylor(n)(x) <= Y1 for n in (1, 2, 3) for x in (X0, 0, X1))


@figure("n1-taylor-sqrt", size=(WIDE, 2.5), aspect="auto", alt="A square root curve that starts on the x-axis at x = -1 with a vertical tangent and rises slowly; three polynomial curves agree with it near 0 and separate from it near -1 and toward the right.")
def taylor_sqrt(a):
    a.axes(X0 - 0.3, X1 + 0.5, Y0, Y1, xticks=[-1, 1, 2, 3], yticks=[1, 2], yticklabels=["", "2"])
    a.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    for n in (1, 2, 3):
        T = taylor(n)
        a.function(T, X0, X1, color="accent", width=style.VECTOR)
        a.label((X1, T(X1)), f"T_{n}", pos="right", size="footnotesize", color="accent")
    a.function(f, X0, X1, n=600, color="ink", width=style.CURVE)
    a.point((X0, 0))
    a.label((X1, f(X1)), r"\sqrt{1+x}", pos="right", size="footnotesize")
