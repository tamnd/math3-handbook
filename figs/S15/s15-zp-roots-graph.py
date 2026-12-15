"""S15, Chapter 6, fig:zp-roots-graph (02-zp-quadratic.md).

The graph of y = x^2 - x - 6 = (x - 3)(x + 2). It meets the x-axis at the roots -2 and 3, and the y-axis at -6. The
program checks the factorization at many points and the two roots.
"""

from mhb.figlib import HALF, figure


def f(x):
    return x * x - x - 6


assert all(abs(f(x / 7) - (x / 7 - 3) * (x / 7 + 2)) < 1e-12 for x in range(-30, 30))
assert f(-2) == 0 and f(3) == 0 and f(0) == -6


@figure("s15-zp-roots-graph", size=(HALF, 2.6), aspect="auto", alt="A parabola that opens upwards. It crosses the x-axis at x = -2 and x = 3, marked with dots, and crosses the y-axis at -6. Its lowest point is between the two roots.")
def roots_graph(c):
    c.axes(-3.5, 4.5, -7, 6, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-6, -4, -2, 2, 4], grid=True)
    c.function(f, -3.2, 4.2, ymax=7)
    c.point((-2, 0), color="accent")
    c.point((3, 0), color="accent")
    c.point((0, -6), color="ink")
    c.label((3.6, 3.6), "y = x^2 - x - 6", pos="left", size="footnotesize")
