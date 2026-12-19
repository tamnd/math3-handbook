"""C1, Chapter 12, fig:stf-adams-regions. The regions of absolute stability of the Adams methods, found on a grid as
the set where every root of rho(zeta) - z sigma(zeta) has size at most 1, with the curves where the largest root has
size 1. (a) AB1 to AB4. (b) AM3 to AM5 (AM1 and AM2 contain the whole left half plane and are not drawn). The program
checks where each region meets the negative real axis: -2, -1, -6/11 and -3/10 for AB1 to AB4, and -6, -3 and -1.837
for AM3 to AM5, and that the AB3 region pokes into the right half plane (to about Re z = 0.1)."""

import numpy as np

from _lmm import ab, am
from _stf import contours, draw_boundary, grid, maxroot
from mhb.figlib import WIDE, figure
from mhb.figlib.style import SERIES_DASH


def coeffs(m):
    return [float(a) for a in m[0]], [float(b) for b in m[1]]


AB = [(f"\\text{{AB{p}}}", coeffs(ab(p))) for p in range(1, 5)]
AM = [(f"\\text{{AM{p}}}", coeffs(am(p))) for p in range(3, 6)]
x = np.linspace(-7, 0, 70001) + 0j
CUT = [x[maxroot(*m, x) <= 1 + 1e-9].real.min() for _, m in AB + AM]
for got, want in zip(CUT, [-2, -1, -6 / 11, -0.3, -6, -3, -1.8367]):
    assert abs(got - want) < 1e-3, (got, want)
WA = (-2.2, 0.4, -1.3, 1.3)
WM = (-6.6, 0.8, -3.7, 3.7)
XA, YA, ZA = grid(*WA, 521, 521)
XM, YM, ZM = grid(*WM, 593, 593)
GA = [maxroot(*m, ZA) - 1 for _, m in AB]
GM = [maxroot(*m, ZM) - 1 for _, m in AM]
assert (GA[2][:, XA > 0.05] < 0).any() and not (GA[2][:, XA > 0.1] < 0).any()


def top(xs, ys, g):
    return max((p for ln in contours(xs, ys, g) for p in ln), key=lambda p: p[1])


ALT = ("Two panels in the complex plane. Panel (a) shows four closed curves for AB1 to AB4. AB1 is the circle of "
       "radius 1 about -1. AB2 reaches -1 and 0.8 up. AB3 reaches -0.55 and has two small lobes that cross the "
       "imaginary axis near plus or minus 0.7i. AB4 reaches -0.3 and 0.42 up. The regions shrink as the order goes "
       "up. Panel (b), on a scale about three times larger, shows AM3 reaching -6 and 3.2 up, AM4 reaching -3 and "
       "1.9 up, and AM5 reaching -1.84 and 1.5 up.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-stf-adams-regions", size=(WIDE, 2.6), panels=2, aspect="equal", share=False, alt=ALT)
def plot(a, b):
    for c, (x0, x1, y0, y1), xs, ys, gs, ms, xt, yt in (
            (a, WA, XA, YA, GA, AB, [-2, -1], [-1, 1]), (b, WM, XM, YM, GM, AM, [-6, -4, -2], [-3, -2, -1, 1, 2, 3])):
        halo_axes(c, x0, x1, y0, y1, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=xt,
                  yticks=yt, grid=True, over=0.1 * (x1 - x0) / 2.6)
        for i, ((name, _), g) in enumerate(zip(ms, gs)):
            draw_boundary(c, xs, ys, g, color=f"series{i + 1}", width=1.0, dash=SERIES_DASH[i])
            c.label(top(xs, ys, g), name, pos="above left", size="footnotesize", color=f"series{i + 1}", gap=2,
                    halo=True)
    a.caption = "Adams-Bashforth"
    b.caption = "Adams-Moulton"
