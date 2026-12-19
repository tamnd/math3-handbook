"""A4, Chapter 7, fig:rcrt-hermite. A cubic with given values and slopes at two points.

The ideals (x^2) and ((x - 1)^2) of R[x] are coprime. A class modulo x^2 is fixed by the value and the slope at 0,
and a class modulo (x - 1)^2 by the value and the slope at 1. The cubic f = x + x^2 - x^3 has f(0) = 0, f'(0) = 1,
f(1) = 1 and f'(1) = 0, and it is the only polynomial of degree at most 3 with these four data. Short tangent
segments show the two slopes. The program checks the four data and that the remainders of f modulo x^2 and modulo
(x - 1)^2 are x and 1.
"""

from mhb.figlib import WIDE, figure, style

C = [0, 1, 1, -1]       # f = x + x^2 - x^3, constant term first


def f(x):
    return sum(a * x**k for k, a in enumerate(C))


def df(x):
    return sum(k * a * x**(k - 1) for k, a in enumerate(C) if k)


assert (f(0), df(0), f(1), df(1)) == (0, 1, 1, 0)
# f = x (mod x^2); with t = x - 1, f = 1 + 0 t - 2 t^2 - t^3, so f = 1 (mod (x - 1)^2)
for t in range(-3, 4):
    assert f(t + 1) == 1 - 2 * t**2 - t**3

ALT = ("The graph of f = x + x^2 - x^3 for x from -0.6 to 1.5. It passes through (0, 0) with slope 1 and through "
       "(1, 1) with slope 0, and short tangent segments at the two points show the slopes.")


@figure("a4-rcrt-hermite", size=(WIDE, 2.2), alt=ALT)
def hermite(c):
    c.axes(-0.7, 1.6, -0.6, 1.5, xlabel="x", ylabel="", xticks=[1], yticks=[1], zero="")
    c.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
    c.function(f, -0.6, 1.5, ymax=1.5, color="accent", width=style.CURVE)
    for a in (0, 1):
        s, h = df(a), 0.35
        c.segment((a - h, f(a) - s * h), (a + h, f(a) + s * h), color="ink", width=0.8)
        c.point((a, f(a)), color="ink", r=2.0)
    c.label((-0.08, 0.3), r"f(0) = 0,\ f'(0) = 1", pos="left", size="footnotesize")
    c.label((1, 1), r"f(1) = 1,\ f'(1) = 0", pos="above", size="footnotesize", gap=6)
