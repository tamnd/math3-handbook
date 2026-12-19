"""N5, Chapter 12, fig:gz-zeta-real.

(a) The zeta function on the real line from -10 to 10, cut at -3 and 4, with the pole at 1, zeta(0) = -1/2 and
zeta(2) = pi^2/6 = 1.645. (b) The values 100 zeta(x) for -10 <= x <= 0, with the trivial zeros at -2, -4, -6, -8 and
-10; between two of them the turning values are small: 0.0092 near -2.72, -0.0040 near -4.94, 0.0042 near -7.08
and -0.0079 near -9.17.

The method: the program computes zeta by the alternating series with Borwein's weights for x >= 1/2 and by the
functional equation with the Lanczos gamma for x < 1/2, and checks zeta(-1) = -1/12, zeta(-3) = 1/120, the values
quoted, the zeros at the negative even integers, and that zeta < 0 on (0, 1).
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 60
D = []
_s, _term = 0.0, 1.0
for _i in range(N + 1):
    if _i:
        _term *= (N + _i - 1) * 4 * (N - _i + 1) / ((2 * _i) * (2 * _i - 1))
    _s += _term
    D.append(_s)


def zeta(x):
    if x < 0.5:
        return 2 ** x * math.pi ** (x - 1) * math.sin(math.pi * x / 2) * math.gamma(1 - x) * zeta(1 - x)
    eta = sum((-1) ** k * (D[N] - D[k]) / D[N] * (k + 1) ** (-x) for k in range(N))
    return eta / (1 - 2 ** (1 - x))


assert abs(zeta(2) - math.pi ** 2 / 6) < 1e-13 and abs(zeta(1e-6) + 0.5) < 2e-6
assert abs(zeta(-1) + 1 / 12) < 1e-13 and abs(zeta(-3) - 1 / 120) < 1e-14
for n in range(1, 6):
    assert abs(zeta(-2.0 * n)) < 1e-15
assert all(zeta(k / 20) < 0 for k in range(1, 20))


def turn(a, b):
    xs = [a + (b - a) * k / 2000 for k in range(2001)]
    return max(xs, key=lambda x: abs(zeta(x)))


TURNS = [turn(-2.0 * k - 2, -2.0 * k) for k in range(1, 5)]
assert [(round(x, 2), round(zeta(x), 4)) for x in TURNS] == [
    (-2.72, 0.0092), (-4.94, -0.004), (-7.08, 0.0042), (-9.17, -0.0079)]


def piece(a, b, lo, hi, scale=1.0, n=400):
    pts = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        y = scale * zeta(x)
        if lo <= y <= hi:
            pts.append((x, y))
    return pts


ALT = ("Left: the graph of zeta on the real line from -10 to 10. It is close to 0 left of -1, passes through -1/2 "
       "at 0, falls to minus infinity at the dashed line x = 1, comes down from plus infinity right of it, and tends "
       "to 1. Right: one hundred times zeta between -10 and 0, which oscillates with zeros at -2, -4, -6, -8 and "
       "-10.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-gz-zeta-real", size=(FULL, 1.6), panels=2, share=False, aspect="auto", alt=ALT)
def zeta_real(a, b):
    halo_axes(a, -10, 10, -3, 4, xlabel="x", ylabel="", xticks=[-10, -5, 5], yticks=[-2, 2, 4], zero="")
    a.segment((1, -3), (1, 4), color="muted", dash="dashed")
    a.curve(piece(-10, 1 - 1e-3, -3, 4, n=800), color="accent")
    a.curve(piece(1 + 1e-3, 10, -3, 4, n=800), color="accent")
    a.point((0, -0.5))
    a.point((2, math.pi ** 2 / 6), label=r"\pi^2/6", pos="above right")
    a.caption = r"$\zeta(x)$"
    halo_axes(b, -10, 0, -1, 1, xlabel="x", ylabel="", xticks=[-10, -8, -6, -4, -2], yticks=[-1, 1], origin=(0, 0))
    b.curve(piece(-10, -0.01, -1, 1, scale=100.0, n=800), color="accent")
    for n in range(1, 6):
        b.point((-2.0 * n, 0))
    b.caption = r"$100\,\zeta(x)$"
