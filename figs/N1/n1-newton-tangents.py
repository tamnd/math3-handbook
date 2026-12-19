"""N1, Chapter 13, fig:num-newton-tangents. Three steps of Newton's method for f(x) = x^3 - x - 1 from x_0 = 2.

Each panel shows the graph of f, the tangent at (x_n, f(x_n)), and the point x_{n+1} where the tangent meets the
axis: x_1 = 1.5455, x_2 = 1.3596, x_3 = 1.3258. The windows shrink from panel to panel, so that each step stays
visible; the root p = 1.3247 is the hollow point. The program computes the steps with x - f(x)/f'(x), checks that
each x_{n+1} is the zero of the tangent line, and checks the values of the caption.
"""

from mhb.figlib import FULL, figure, style


def f(x):
    return x ** 3 - x - 1


def df(x):
    return 3 * x * x - 1


P = 1.324717957244746
X = [2.0]
for _ in range(3):
    X.append(X[-1] - f(X[-1]) / df(X[-1]))
assert [round(x, 4) for x in X] == [2.0, 1.5455, 1.3596, 1.3258]
assert all(abs(f(x) + df(x) * (y - x)) < 1e-12 for x, y in zip(X, X[1:]))
assert all(y > P for y in X)

# the window of each panel: (x0, x1, y0, y1)
WIN = [(1.15, 2.1, -0.8, 5.6), (1.25, 1.62, -0.25, 1.75), (1.31, 1.375, -0.06, 0.3)]

ALT = ("Three panels, each with a rising cubic curve. In each, a straight tangent line touches the curve at the "
       "current point and meets the x-axis at the next point, which lies closer to the root. The windows zoom in "
       "from panel to panel.")


@figure("n1-newton-tangents", size=(FULL, 2.0), panels=3, share=True, aspect="auto", alt=ALT)
def tangents(*cs):
    for n, c in enumerate(cs):
        x0, x1, y0, y1 = WIN[n]

        def T(x, y):
            return ((x - x0) / (x1 - x0), (y - y0) / (y1 - y0))

        c.path([T(x0, 0), (1.08, T(x0, 0)[1])], color="ink", width=style.AXIS, arrow="->")
        c.label((1.08, T(x0, 0)[1]), "x", pos="below left", gap=2)
        c.curve([T(x, f(x)) for x in [x0 + (x1 - x0) * k / 120 for k in range(121)]], color="ink")
        xn, xm = X[n], X[n + 1]
        c.segment(T(xm - 0.06 * (xn - xm), -0.06 * f(xn)), T(xn, f(xn)), color="accent", width=style.VECTOR)
        c.helper(T(xn, 0), T(xn, f(xn)))
        c.point(T(xn, f(xn)), color="accent", r=1.5)
        c.point(T(xn, 0), r=1.3, label=f"x_{n}", pos="below", size="footnotesize")
        c.point(T(xm, 0), color="accent", r=1.5, label=f"x_{n + 1}", pos="above left" if n == 0 else "below right", lcolor="accent",
                size="footnotesize")
        c.point(T(P, 0), hollow=True, r=1.7, label="p", pos="above left" if n == 2 else "below", size="footnotesize")
        c.caption = f"step {n + 1}"
