"""N1, Chapter 8, fig:mvt-convex-tangent. A convex graph lies above its tangent lines.

The graph of f(x) = x^2/4 - x/2 + 1 with its tangent lines at -1, 1 and 3, with the slopes -1, 0 and 1. The program
checks the tangent lines and that the graph lies above each of them on [-2, 4.5].
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return x * x / 4 - x / 2 + 1


def df(x):
    return x / 2 - 1 / 2


A = (-1, 1, 3)
assert [df(a) for a in A] == [-1, 0, 1] and [f(a) for a in A] == [1.75, 0.75, 1.75]
for a in A:
    for k in range(-200, 451):
        x = k / 100
        assert f(x) >= f(a) + df(a) * (x - a) - 1e-12


@figure("n1-convex-tangent", size=(WIDE, 2.3), alt="A curve that bends upward, like a bowl. Three short straight lines touch it, on the falling left side, at the lowest point, and on the rising right side. Each line lies below the curve.")
def convex_tangent(c):
    c.axes(-2.2, 4.7, 0, 3.6, xticks=[-1, 1, 3], yticks=[1, 2, 3], origin=(-2.2, 0))
    c.function(f, -2.1, 4.5, color="ink", width=style.CURVE)
    for a in A:
        d = 1.2
        c.segment((a - d, f(a) - df(a) * d), (a + d, f(a) + df(a) * d), color="accent", width=style.VECTOR)
        c.point((a, f(a)), r=1.4)
