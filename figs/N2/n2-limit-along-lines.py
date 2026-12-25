"""N2, Chapter 2, fig:top-limit-along-lines.

The values of f(x, y) = x y^2 / (x^2 + y^4) along three lines and a parabola.
Along y = m x the value is g_m(t) = m^2 t / (1 + m^4 t^2), drawn for m = 1/2, 1, 2 and t in [-2, 2]; each tends to
0 as t -> 0. Along the parabola x = y^2, at the point (t^2, t), the value is 1/2 for each t != 0.

The method: the program checks the formula for g_m against f at sample points, that g_m(t) -> 0, and that
f(t^2, t) = 1/2.
"""

from mhb.figlib import WIDE, figure


def f(x, y):
    return x * y ** 2 / (x ** 2 + y ** 4)


def g(m):
    return lambda t: m ** 2 * t / (1 + m ** 4 * t ** 2)


MS = [0.5, 1.0, 2.0]
for m in MS:
    for t in (-1.7, -0.3, 0.2, 1.1):
        assert abs(g(m)(t) - f(t, m * t)) < 1e-12
    assert abs(g(m)(1e-6)) < 1e-5
for t in (-1.5, -0.1, 0.01, 0.7, 2.0):
    assert abs(f(t ** 2, t) - 0.5) < 1e-12
ALT = ("Axes t and value, for t from -2 to 2. Three curves pass through the origin, one for each line y = m x with m "
       "= 1/2, 1 and 2; each is odd and 0 at t = 0. For m = 1 and m = 2 the curve rises to 1/2 and falls back; for m "
       "= 1/2 it still rises at t = 2. A horizontal dashed line at height 1/2, with a hollow dot at t = 0, gives the "
       "values along the parabola x = y^2.")
NAMES = [r"m = \tfrac12", "m = 1", "m = 2"]
LABEL_T = [1.75, -1.0, -0.25]
POS = ["below", "below", "below"]


@figure("n2-limit-along-lines", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lines(c):
    c.axes(-2.1, 2.1, -0.75, 0.72, xlabel="t", ylabel="", xticks=[-2, -1, 1, 2], yticks=[], zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    for k, m in enumerate(MS):
        c.function(g(m), -2, 2, color=f"series{k + 1}", dash=["solid", "dashed", "dotted"][k], width=1.1)
    for k, m in enumerate(MS):
        t = LABEL_T[k]
        c.label((t, g(m)(t)), NAMES[k], pos=POS[k], color=f"series{k + 1}")
    c.segment((-2, 0.5), (2, 0.5), color="series4", width=1.1, dash="dash dot")
    c.point((0, 0.5), color="series4", hollow=True)
    c.label((-1.3, 0.5), "x = y^2", pos="above", color="series4")
    c.label((2, 0.5), r"\tfrac12", pos="right", color="series4")
