"""F8, Chapter 5, fig:acfm-opening. Two parabolas with the common root 2.

The program finds the integer roots of x^2 - 3x + 2 and x^2 - x - 2, checks that 2 is the only common root, and checks
that R(a, b, c, d) = (b - d)^2 - (a - c)(bc - ad) is 0 for a, b, c, d = -3, 2, -1, -2.
"""

from mhb.figlib import FULL, figure

A, B, C, D = -3, 2, -1, -2


def f(x):
    return x * x + A * x + B


def g(x):
    return x * x + C * x + D


R = (B - D) ** 2 - (A - C) * (B * C - A * D)
ROOTS_F = [x for x in range(-10, 11) if f(x) == 0]
ROOTS_G = [x for x in range(-10, 11) if g(x) == 0]
assert ROOTS_F == [1, 2] and ROOTS_G == [-1, 2] and set(ROOTS_F) & set(ROOTS_G) == {2} and R == 0

ALT = ("Axes from x = -2 to 4. Two parabolas open upward. The first, y = x^2 - 3x + 2, crosses the x axis at 1 and 2. "
       "The second, dashed, y = x^2 - x - 2, crosses it at -1 and 2. The common point (2, 0) is a filled dot; the "
       "other roots are hollow dots.")


@figure("f8-acfm-opening", size=(FULL * 0.95, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-2, 4, -2.5, 6, xticks=range(-2, 5), yticks=(-2, 2, 4, 6), xlabel="x", ylabel="y")
    c.function(f, -1.0, 4.0, ymax=6.2, color="accent")
    c.function(g, -2.0, 3.3, ymax=6.2, color="ink", dash="dashed")
    c.label((3.7, f(3.7)), "y = x^2 - 3x + 2", pos="right", size="footnotesize", color="accent")
    c.label((-1.75, g(-1.75)), "y = x^2 - x - 2", pos="right", size="footnotesize", gap=6)
    for x in (1, -1):
        c.point((x, 0), r=2.2, hollow=True, color="muted")
    c.point((2, 0), r=2.8, color="accent")
