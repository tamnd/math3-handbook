"""N1, Chapter 8, fig:mvt-rolle. Rolle's theorem with two horizontal tangents.

The graph of f(x) = 1 + x(x - 2.6)(x - 4)/5 on [0, 4], with f(0) = f(4) = 1. The zeros of
f'(x) = (3x^2 - 13.2x + 10.4)/5 are about 1.0281 and 3.3719, a local maximum and a local minimum, with horizontal
tangent lines. The program checks the end values, the zeros of f' and the signs of f' between them.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style


def f(x):
    return 1 + 0.2 * x * (x - 2.6) * (x - 4)


def df(x):
    return 0.2 * (3 * x * x - 13.2 * x + 10.4)


C1 = (13.2 - sqrt(13.2 ** 2 - 12 * 10.4)) / 6
C2 = (13.2 + sqrt(13.2 ** 2 - 12 * 10.4)) / 6
assert f(0) == 1 and abs(f(4) - 1) < 1e-12
assert abs(C1 - 1.0281) < 1e-4 and abs(C2 - 3.3719) < 1e-4
assert abs(df(C1)) < 1e-12 and abs(df(C2)) < 1e-12
assert df(0.5) > 0 and df(2) < 0 and df(3.8) > 0
assert 1.9 < f(C1) < 2.0 and 0.6 < f(C2) < 0.7


@figure("n1-rolle", size=(WIDE, 2.4), alt="A curve that starts at height 1 at x = 0, rises to a hump near x = 1, falls below height 1 to a dip near x = 3.4, and returns to height 1 at x = 4. A dashed line at height 1 joins the two end points. Short horizontal lines touch the hump and the dip.")
def rolle(c):
    c.axes(0, 4.4, 0, 2.3, xticks=[4], yticks=[1, 2])
    c.segment((0, 1), (4, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.function(f, 0, 4, color="ink", width=style.CURVE)
    for x0 in (C1, C2):
        y0 = f(x0)
        c.segment((x0 - 0.5, y0), (x0 + 0.5, y0), color="accent", width=style.VECTOR)
        c.segment((x0, 0), (x0, y0), color="muted", width=style.CONSTR, dash="dotted")
        c.point((x0, y0), r=1.4)
    c.label((C1, 0), "c_1", pos="below", size="footnotesize")
    c.label((C2, 0), "c_2", pos="below", size="footnotesize")
    c.point((0, 1), r=1.4)
    c.point((4, 1), "(4, 1)", pos="above right", size="footnotesize")
