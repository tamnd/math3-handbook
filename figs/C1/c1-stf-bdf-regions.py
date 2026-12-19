"""C1, Chapter 12, fig:stf-bdf-regions. The regions of absolute stability of BDF1 to BDF6. Each region is the outside
of a bounded set (white) that holds the point 1/beta_k where rho - z sigma loses its top coefficient. The dashed rays
make the angle alpha with the negative real axis: the method is A(alpha)-stable, and alpha is the largest angle for
which the sector |arg(-z)| < alpha lies in the region. The program finds alpha from the boundary locus as the least
value of pi - |arg z| over its points, checks the angles 90, 90, 86.03, 73.35, 51.84 and 17.84 degrees, checks that
the largest root is at most 1 at z = -R e^{+-i(alpha - 0.5 degrees)} for R up to 10^3, and checks that the white
set reaches 2, 4, 6.67, 10.67, 17.07 and 27.73 on the real axis."""

import cmath
import math

import numpy as np

from _lmm import bdf
from _stf import draw_boundary, fill_outside, grid, locus, maxroot
from mhb.figlib import FULL, figure

M = [([float(a) for a in bdf(k)[0]], [float(b) for b in bdf(k)[1]]) for k in range(1, 7)]
ANG, REACH, WIN, GR = [], [], [], []
for k, (al, be) in enumerate(M, 1):
    lo = locus(al, be, 20000)
    lo = lo[np.abs(lo) > 1e-6]
    ANG.append(math.degrees(np.min(math.pi - np.abs(np.angle(lo)))))
    REACH.append(lo.real.max())
    r = REACH[-1]
    w = (-0.45 * r, 1.15 * r, -0.8 * r, 0.8 * r)
    WIN.append(w)
    xs, ys, Z = grid(*w, 321, 321)
    GR.append((xs, ys, maxroot(al, be, Z + 1e-7 * (1 + 1j)) - 1))
for got, want in zip(ANG, [90, 90, 86.03, 73.35, 51.84, 17.84]):
    assert abs(got - want) < 0.01, (got, want)
for got, want in zip(REACH, [2, 4, 6.667, 10.667, 17.07, 27.73]):
    assert abs(got - want) < 0.01, (got, want)
for (al, be), a in zip(M, ANG):
    t = math.radians(min(a, 90) - 0.5)
    zs = np.array([-R * cmath.exp(s * 1j * t) for R in np.geomspace(1e-3, 1e3, 61) for s in (1, -1)])
    assert maxroot(al, be, zs).max() <= 1 + 1e-9

ALT = ("Six panels in two rows, BDF1 to BDF6, each a part of the complex plane with the stable region shaded and a "
       "white set on the right where the method is not stable. For BDF1 the white set is the disc of radius 1 about "
       "1, and for BDF2 it is an oval through 0 and 4; both stay in the right half plane. From BDF3 on the white set "
       "grows (it reaches 6.67, 10.67, 17.07 and 27.73 on the real axis) and bulges into the left half plane near "
       "the imaginary axis. Dashed rays from 0 mark the angle alpha: 86.03 degrees for BDF3, 73.35 for BDF4, 51.84 "
       "for BDF5 and 17.84 for BDF6.")


# The tick labels that the boundary or a dashed line of the angle runs through, per panel: (text, "below") on the
# real axis, (text, "left") on the imaginary axis.
CROSSED = {1: {("2", "below")}, 2: {("4", "below")}, 4: {("10", "below"), ("-5", "left"), ("5", "left")},
           6: {("-10", "below"), ("30", "below"), ("10", "left"), ("-10", "left")}}


@figure("c1-stf-bdf-regions", size=(FULL, 3.5), panels=6, cols=3, aspect="equal", share=False, alt=ALT)
def plot(*cs):
    for k, (c, (x0, x1, y0, y1), (xs, ys, G), a) in enumerate(zip(cs, WIN, GR, ANG), 1):
        r = REACH[k - 1]
        step = {1: 1, 2: 2, 3: 4, 4: 5, 5: 10, 6: 10}[k]
        xt = [v for v in range(-30, 40, step) if x0 < v < x1 and v != 0]
        yt = [v for v in range(-30, 40, step) if y0 < v < y1 and v != 0]
        c.axes(x0, x1, y0, y1, xlabel="", ylabel="", xticks=xt, yticks=yt, grid=False, over=0.03 * r, zero="")
        for it in c.items:
            if it["kind"] == "label" and (it["text"].strip("$"), it["pos"]) in CROSSED.get(k, ()):
                it["halo"] = True
        fill_outside(c, xs, ys, G, color="accent", k=0.85)
        draw_boundary(c, xs, ys, G, color="accent", width=0.9)
        c.path([(x0, 0), (x1, 0)], color="ink", width=0.4)
        c.path([(0, y0), (0, y1)], color="ink", width=0.4)
        for v in xt:
            c.path([(v, -0.02 * r), (v, 0.02 * r)], color="ink", width=0.4)
        for v in yt:
            c.path([(-0.02 * r, v), (0.02 * r, v)], color="ink", width=0.4)
        if a < 89.99:
            t = math.radians(a)
            L = min(-x0, y1 / math.sin(t)) * 0.98
            for s in (1, -1):
                c.path([(0, 0), (-L * math.cos(t), s * L * math.sin(t))], color="ink", width=0.6, dash="dashed")
            c.caption = f"BDF{k}, $\\alpha = {a:.2f}^\\circ$"
        else:
            c.caption = f"BDF{k}, $\\alpha = 90^\\circ$"
