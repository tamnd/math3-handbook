"""N1, Chapter 7, fig:der-derivative-graph. A function above its derivative.

Above, f(x) = x^4 - 2x^2 on [-1.45, 1.45]; below, f'(x) = 4x^3 - 4x on the same x-axis. The dotted lines mark the zeros
-1, 0, 1 of f', where the tangent of f is horizontal. The program checks the zeros and the signs of f' between them.
"""

from mhb.figlib import FULL, figure, style


def f(x):
    return x ** 4 - 2 * x * x


def df(x):
    return 4 * x ** 3 - 4 * x


assert all(df(z) == 0 for z in (-1, 0, 1))
assert df(-1.2) < 0 < df(-0.5) and df(0.5) < 0 < df(1.2)
h = 1e-6
assert all(abs((f(x + h) - f(x - h)) / (2 * h) - df(x)) < 1e-6 for x in (-1.3, -0.4, 0.7, 1.4))
X = 1.45
assert abs(f(X) - 0.2155) < 1e-3 and abs(df(X) - 6.39) < 1e-2


@figure("n1-derivative-graph", size=(FULL, 3.4), panels=2, cols=1, share=False, aspect="auto", alt="Above, a W-shaped curve with two low points at x = -1 and x = 1 and a high point at x = 0. Below, an S-shaped cubic that crosses zero at -1, 0 and 1. Dotted vertical lines join the turning points of the upper curve to the zeros of the lower one.")
def derivative_graph(a, b):
    a.axes(-1.55, 1.55, -1.3, 0.8, xticks=[-1, 1], yticks=[-1])
    a.function(f, -X, X, color="ink", width=style.CURVE)
    b.axes(-1.55, 1.55, -6.6, 6.6, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-4, 4])
    b.function(df, -X, X, color="accent", width=style.CURVE)
    for z in (-1, 1):
        a.segment((z, 0.8), (z, -1.3), color="muted", width=style.CONSTR, dash="dotted")
        b.segment((z, 6.6), (z, -6.6), color="muted", width=style.CONSTR, dash="dotted")
    for z in (-1, 0, 1):
        a.point((z, f(z)), r=1.4)
        b.point((z, 0), color="accent", r=1.4)
    a.caption = r"$f(x) = x^4 - 2x^2$"
    b.caption = r"$f'(x) = 4x^3 - 4x$"
