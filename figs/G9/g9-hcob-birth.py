"""G9, Chapter 9, fig:hcob-birth. Two critical points that meet, and the sets x^3 - 3x + y^2 <= c.

Upper row: the graphs of u_t(x) = x^3 - 3 t x. Lower row: the regions |y| <= sqrt(c - x^3 + 3 x). The program checks the
critical points of u_t and the ends of the regions.
"""

import numpy as np

from mhb.figlib import FULL, figure

LOW, SX = 2.35, 0.42


def u(x, t):
    return x ** 3 - 3 * t * x


assert np.allclose([u(-1, 1), u(1, 1), u(0, 0)], [2, -2, 0])
ROOT = max(np.roots([1, 0, -3, -3]).real)                       # x^3 - 3x = 3
assert np.isclose(u(ROOT, 1), 3) and np.isclose(u(-ROOT, 1), -3)
ENDS = {-3: [(-2.9, -ROOT)], 0: [(-2.9, -3 ** 0.5), (0, 3 ** 0.5)], 3: [(-2.9, ROOT)]}

ALT = ("Six panels. Above, three cubic curves: the first has a maximum and a minimum, the second a flat point, the third always "
       "rises. Below, three shaded regions in the plane: the first is open to the left, the second has in addition a separate "
       "disc, in the third the disc is joined to the region.")


@figure("g9-hcob-birth", size=(FULL, 3.05), panels=6, cols=3, share=True, alt=ALT)
def birth(a, b, c, d, e, f):
    for ax, t in ((a, 1), (b, 0), (c, -1)):
        ax.view(-2.9, 2.6, -1.75, 1.75)
        ax.path([(-2.4, 0), (2.5, 0)], color="muted", width=0.7, arrow="->")
        x = np.linspace(-2.3, 2.3, 231)
        y = SX * u(x, t)
        ok = np.abs(y) <= 1.65
        ax.path(np.stack([x[ok], y[ok]], axis=1), color="series1", width=1.4)
        for p in ((-1, 1) if t == 1 else (0,) if t == 0 else ()):
            ax.point((p, SX * u(p, t)), color="ink", r=2.2)
        ax.label((2.55, -1.42), f"t = {t}", pos="left", gap=0)
    for ax, level in ((d, -3), (e, 0), (f, 3)):
        ax.view(-2.9, 2.6, -LOW, LOW + 0.85)
        for x0, x1 in ENDS[level]:
            s = np.linspace(0, 1, 161)
            x = x0 + (x1 - x0) * (1 - (1 - s) ** 2) if x0 < -2 else x0 + (x1 - x0) * (1 - np.cos(np.pi * s)) / 2
            y = np.sqrt(np.maximum(level - u(x, 1), 0))
            y[-1] = 0
            z = np.minimum(y, LOW)
            pts = np.stack([np.r_[x, x[::-1]], np.r_[z, -z[::-1]]], axis=1)
            ax.region(pts, color="series2", k=0.72)
            ok = y < LOW
            edge = np.concatenate([np.stack([x[ok], y[ok]], axis=1), np.stack([x[ok], -y[ok]], axis=1)[::-1]])
            ax.path(edge, color="series2", width=1.3)
        for p in ((1,), (-1, 1), (-1, 1))[(-3, 0, 3).index(level)]:
            if u(p, 1) <= level:
                ax.point((p, 0), color="ink", r=2.2)
        ax.label((-2.75, LOW + 0.5), f"c = {level}", pos="right", gap=0)
