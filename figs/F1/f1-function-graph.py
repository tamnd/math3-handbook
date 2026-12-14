"""F1, Chapter 5, fig:fun-function-graph. The graph of f(x) = x^2 - 1 on [-2, 2] as a set of points of the plane.

Each vertical line meets the graph exactly once: the dashed line x = 1.5 meets it at (1.5, 1.25). The method: the
curve is the set of the points (x, f(x)); the program checks the marked point against f.
"""

from mhb.figlib import figure, style


def f(x):
    return x * x - 1


X0 = 1.5
assert abs(f(X0) - 1.25) < 1e-12

ALT = ("Axes with the parabola y = x^2 - 1 from x = -2 to 2, its lowest point at (0, -1). A dashed vertical line at "
       "x = 1.5 meets the parabola at one marked point, (1.5, 1.25).")


@figure("f1-function-graph", size=(2.6, 2.3), alt=ALT)
def graph(c):
    c.axes(-2.2, 2.2, -1.4, 3.2, xticks=[-2, -1, 1, 2], yticks=[-1, 1, 2, 3])
    c.function(f, -2.0, 2.0, color="accent", width=style.CURVE)
    c.segment((X0, -1.4), (X0, 3.3), color="muted", dash="dashed")
    c.point((X0, f(X0)), color="ink", r=2.0)
    c.label((X0, f(X0)), "(1.5,\\, 1.25)", pos="right", size="footnotesize")
    c.label((-1.95, 3.0), "y = x^2 - 1", pos="right", color="accent", size="footnotesize")
