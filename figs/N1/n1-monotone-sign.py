"""N1, Chapter 8, fig:mvt-monotone-sign. The sign of f' and where f rises.

Above, f(x) = x^3/3 - x^2 - 3x on [-2.5, 5], with f(-1) = 5/3 and f(3) = -9. Below, f'(x) = (x + 1)(x - 3) with its signs
+, -, +. The parts of the graph of f over the intervals where f' > 0 are drawn in colour. The program checks the
values and that f increases exactly where f' > 0 on a grid.
"""

from mhb.figlib import FULL, figure, style


def f(x):
    return x ** 3 / 3 - x * x - 3 * x


def df(x):
    return (x + 1) * (x - 3)


assert abs(f(-1) - 5 / 3) < 1e-12 and f(3) == -9
xs = [-2.5 + 7.5 * k / 600 for k in range(601)]
for u, v in zip(xs, xs[1:]):
    m = (u + v) / 2
    assert (f(v) > f(u)) == (df(m) > 0) or abs(df(m)) < 0.05


@figure("n1-monotone-sign", size=(FULL, 3.4), panels=2, cols=1, share=False, aspect="auto", alt="Above, a cubic curve that rises to a hump at x = -1, falls to a dip at x = 3 and rises again; the rising parts are coloured. Below, an upward parabola that crosses zero at -1 and 3, with plus signs outside these zeros and a minus sign between them.")
def monotone_sign(a, b):
    a.axes(-2.7, 5.2, -9.8, 2.6, xticks=[-1, 3], xticklabels=["", ""], yticks=[-9])
    a.function(f, -2.5, -1, color="accent", width=style.CURVE)
    a.function(f, -1, 3, color="ink", width=style.CURVE)
    a.function(f, 3, 5, color="accent", width=style.CURVE)
    b.axes(-2.7, 5.2, -4.8, 8.8, xticks=[-1, 3], xticklabels=["", ""], yticks=[-4, 4])
    for p in (a, b):
        p.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
        p.label((3, 0), "3", pos="below right", size="footnotesize", gap=2.6)
    b.function(df, -2.5, 4.6, color="ink", width=style.CURVE)
    for z in (-1, 3):
        a.segment((z, 2.6), (z, -9.8), color="muted", width=style.CONSTR, dash="dotted")
        b.segment((z, 8.8), (z, -4.8), color="muted", width=style.CONSTR, dash="dotted")
        a.point((z, f(z)), r=1.4)
        b.point((z, 0), r=1.4)
    b.label((-2.0, 1.2), "+", pos="center")
    b.label((1.0, -1.6), "-", pos="center")
    b.label((4.2, 1.2), "+", pos="center")
    a.caption = r"$f(x) = \tfrac13 x^3 - x^2 - 3x$"
    b.caption = r"$f'(x) = (x + 1)(x - 3)$"
