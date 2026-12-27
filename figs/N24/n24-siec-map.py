"""N24, Chapter 7, fig:siec-map. The operators L, T and N, joined by d/dx.

The program checks the factors 1/n, 1 and -(n + 1) with differences: the derivative of L(phi') is T(phi'), and it is the
finite part of phi, for phi = sqrt(1 - t^2) U_n.
"""

import math

from mhb.figlib import FULL, figure, tint


def cheb_t(n, x):
    return math.cos(n * math.acos(x))


def cheb_u(n, x):
    s = math.acos(x)
    return math.sin((n + 1) * s) / math.sin(s)


for _n in (1, 2, 5):
    for _x in (-0.7, 0.1, 0.6):
        _h = 1e-5
        # d/dx (T_n/n) = U_{n-1}, d/dx (-T_{n+1}) = -(n + 1) U_n, d/dt (sqrt U_n) = -(n + 1) T_{n+1}/sqrt
        assert abs((cheb_t(_n, _x + _h) - cheb_t(_n, _x - _h)) / (2 * _h * _n) - cheb_u(_n - 1, _x)) < 1e-6
        _r = [math.sqrt(1 - y * y) * cheb_u(_n, y) for y in (_x - _h, _x + _h)]
        assert abs((_r[1] - _r[0]) / (2 * _h) + (_n + 1) * cheb_t(_n + 1, _x) / math.sqrt(1 - _x * _x)) < 1e-6

ALT = ("Three rows with a box for a density on the left, an arrow, and a box for a value on the right. First row: L takes T n "
       "over the root to T n over n. Second row: T takes the same density to U n minus 1. Third row: N takes the root times U n "
       "to minus (n + 1) times U n. On the right, arrows with d/dx go down from the first box to the second one and from the "
       "second one to the third one. On the left, an arrow with d/dt goes up from the third box to the second one.")
W, H, GAP, STEP = 2.5, 1.1, 2.0, 1.95


@figure("n24-siec-map", size=(FULL * 0.72, 3.0), alt=ALT)
def operators(c):
    rows = ((r"\frac{T_n}{\sqrt{1 - t^2}}", "L", r"\frac1n \, T_n", r"\frac1n"),
            (r"\frac{T_n}{\sqrt{1 - t^2}}", "T", r"U_{n-1}", "1"),
            (r"\sqrt{1 - t^2} \, U_n", "N", r"-(n + 1) \, U_n", r"-(n + 1)"))
    x1 = W + GAP
    for i, (density, name, value, factor) in enumerate(rows):
        y = -i * STEP
        for x, tex, color in ((0, density, "series1"), (x1, value, "series2")):
            c.rounded_rect(x, y - H / 2, x + W, y + H / 2, 0.12, color="ink", width=0.8, fill=tint(color, 0.9))
            c.label((x + W / 2, y), tex, pos="center", size="footnotesize")
        c.arrow((W + 0.12, y), (x1 - 0.12, y), width=1.0)
        c.label((W + GAP / 2, y), name, pos="above", gap=3)
        c.label((W + GAP / 2, y), factor, pos="below", size="scriptsize", color="muted", gap=3)
    for i in (0, 1):
        c.arrow((x1 + W / 2, -i * STEP - H / 2 - 0.08), (x1 + W / 2, -(i + 1) * STEP + H / 2 + 0.08), color="muted")
        c.label((x1 + W / 2, -(i + 0.5) * STEP), r"\frac{d}{dx}", pos="right", size="footnotesize", color="muted", gap=4)
    c.arrow((W / 2, -2 * STEP + H / 2 + 0.08), (W / 2, -STEP - H / 2 - 0.08), color="muted")
    c.label((W / 2, -1.5 * STEP), r"\frac{d}{dt}", pos="left", size="footnotesize", color="muted", gap=4)
    c.text((W / 2, H / 2 + 0.28), "densities", size="footnotesize")
    c.text((x1 + W / 2, H / 2 + 0.28), "values", size="footnotesize")
