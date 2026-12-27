"""N23, Chapter 6, fig:sdpt-airy. Ai and Bi with the leading terms of their expansions.

The functions come from their power series. The program checks the numbers at 5 and -5 of the text, and the bound
0.115/zeta for the difference of sqrt(pi) x^(1/4) Ai(-x) and cos(zeta - pi/4).
"""

import math

from mhb.figlib import FULL, figure

C1 = 3 ** (-2 / 3) / math.gamma(2 / 3)
C2 = 3 ** (-1 / 3) / math.gamma(1 / 3)


def series(x):
    """The solutions of w'' = xw with the values 1, 0 and the derivatives 0, 1 at 0."""
    f = g = 0.0
    s, t = 1.0, x
    for k in range(1, 80):
        f, g = f + s, g + t
        s *= x**3 / ((3 * k - 1) * (3 * k))
        t *= x**3 / ((3 * k) * (3 * k + 1))
    return f, g


def ai(x):
    f, g = series(x)
    return C1 * f - C2 * g


def bi(x):
    f, g = series(x)
    return math.sqrt(3) * (C1 * f + C2 * g)


def lead(x):
    """The leading terms of Ai and Bi."""
    r = abs(x)
    z, m = 2 / 3 * r**1.5, 1 / (math.sqrt(math.pi) * r**0.25)
    if x > 0:
        return m / 2 * math.exp(-z), m * math.exp(z)
    return m * math.cos(z - math.pi / 4), -m * math.sin(z - math.pi / 4)


for _x, _u, _v, _lu, _lv in ((5, 1.083444e-4, 657.7920, 1.092981e-4, 651.2122), (-5, 0.350761, -0.138369, 0.349681, -0.141689)):
    assert abs(bi(_x) / _v - 1) < 1e-5 and abs(lead(_x)[0] / _lu - 1) < 1e-5 and abs(lead(_x)[1] / _lv - 1) < 1e-5
    assert abs(ai(_x) / _u - 1) < 1e-5
for _k in range(1, 161):
    _r = _k / 20
    _z, _m = 2 / 3 * _r**1.5, math.sqrt(math.pi) * _r**0.25
    assert abs(_m * (ai(-_r) - lead(-_r)[0])) < 0.115 / _z and abs(_m * (bi(-_r) - lead(-_r)[1])) < 0.115 / _z

ALT = ("Two waves on the left side with slowly falling height towards the left. On the right side Ai falls to 0 and Bi rises "
       "out of the picture. Dashed curves lie on the solid ones, and near 0 they leave them and bend up.")


@figure("n23-sdpt-airy", size=(FULL * 0.95, 2.6), aspect="auto", alt=ALT)
def airy(c):
    y0, y1 = -0.62, 1.2
    c.axes(-8, 3, y0, y1, xlabel="x", ylabel="", xticks=[-8, -6, -4, -2, 0, 2], yticks=[-0.5, 0, 0.5, 1],
           origin=(-8, y0), over=0.1, zero="")
    c.segment((-8, 0), (3, 0), color="muted", width=0.5)
    c.segment((0, y0), (0, y1), color="muted", width=0.5)
    for i, fun, col in ((0, ai, "series1"), (1, bi, "series2")):
        for a, b in ((-8, -0.002), (0.002, 3)):
            run = []
            for k in range(1201):
                x = a + (b - a) * k / 1200
                y = lead(x)[i]
                if y0 <= y <= y1:
                    run.append((x, y))
                elif run:
                    c.path(run[::3] + run[-1:], color="ink", width=0.8, dash="dashed")
                    run = []
            if run:
                c.path(run[::3] + run[-1:], color="ink", width=0.8, dash="dashed")
        top = next((k / 1000 for k in range(3001) if fun(k / 1000) > y1), 3)
        c.function(fun, -8, top, n=400, color=col, width=1.4)
    c.label((1.25, ai(1.25)), r"\mathrm{Ai}", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((0.62, bi(0.62)), r"\mathrm{Bi}", pos="right", size="footnotesize", color="series2", gap=6)
