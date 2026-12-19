"""N1, Chapter 9, fig:tay-second-derivative-test. The second derivative test, and the cases where it is silent.

(a) f(x) = x^3 - 3x with its Taylor polynomials of degree 2 at -1 and at 1: 2 - 3(x + 1)^2 and -2 + 3(x - 1)^2.
(b) x^3, x^4 and -x^4, all with f'(0) = f''(0) = 0. The program checks the Taylor polynomials and the extrema.
"""

from mhb.figlib import FULL, figure, style


def f(x):
    return x**3 - 3 * x


def p_left(x):
    return 2 - 3 * (x + 1) ** 2


def p_right(x):
    return -2 + 3 * (x - 1) ** 2


for c, p in ((-1, p_left), (1, p_right)):
    assert f(c) == p(c)
    assert all(abs(f(c + h) - p(c + h)) <= abs(h) ** 3 + 1e-12 for h in (-0.3, -0.1, 0.1, 0.3))
assert f(-1) > max(f(-1.2), f(-0.8)) and f(1) < min(f(0.8), f(1.2))


@figure("n1-second-derivative-test", size=(FULL, 2.4), panels=2, cols=2, share=False, aspect="auto", alt="Left, a cubic with a hump at x = -1 and a dip at x = 1, with a downward parabola fitted at the hump and an upward parabola fitted at the dip. Right, three curves through the origin, all flat there: one rising through it, one cup above the axis and one cap below it.")
def second_test(a, b):
    a.axes(-2.4, 2.6, -3.2, 3.2, xticks=[-1, 1], yticks=[-2, 2])
    a.function(p_left, -1.8, -0.35, color="accent", width=style.VECTOR)
    a.function(p_right, 0.35, 1.8, color="accent", width=style.VECTOR)
    a.function(f, -2.1, 2.1, color="ink", width=style.CURVE)
    a.point((-1, 2))
    a.point((1, -2))
    b.axes(-1.6, 1.6, -1.5, 1.5, xticks=[-1, 1], yticks=[-1, 1])
    b.function(lambda x: x**3, -1.12, 1.12, color="ink", width=style.CURVE)
    b.function(lambda x: x**4, -1.08, 1.08, color="accent", width=style.CURVE)
    b.function(lambda x: -(x**4), -1.08, 1.08, color="muted", width=style.CURVE)
    b.label((1.12, 1.12**3), "x^3", pos="right", size="footnotesize")
    b.label((-1.08, 1.08**4), "x^4", pos="left", size="footnotesize", color="accent")
    b.label((1.08, -(1.08**4)), "-x^4", pos="right", size="footnotesize", color="muted")
    a.caption = r"$x^3 - 3x$"
    b.caption = r"$x^3$, $x^4$, $-x^4$"
