"""P6, Chapter 8, fig:mrep-digital. The integrand H_t = phi(B_t / sqrt(1 - t)) / sqrt(1 - t) of F = 1{B_1 > 0}.

(a) The integrand as a function x -> phi(x / sqrt(1 - t)) / sqrt(1 - t) of the value x of B_t, for t = 0.5, 0.9 and
0.99: a bump of the area 1 that grows tall and thin as t -> 1. (b) Its mean square E H_t^2 = 1 / (2 pi sqrt(1 - t^2)),
which blows up at t = 1 but has the integral 1/4 = Var F over [0, 1); the shaded area. The program checks the
values 1.2616 and 3.9894 at x = 0 and the mean squares 0.16684 at t = 0.3 and 0.26526 at t = 0.8 of the test
TestDigital of examples/P6/representation.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _mrep import curve, digital


def msq(t):
    """E H_t^2 for B_t with the variance t."""
    return 1 / (2 * math.pi * math.sqrt(1 - t * t))


TIMES = [0.5, 0.9, 0.99]
assert math.isclose(digital(0.9, 0), 1.2616, abs_tol=5e-5) and math.isclose(digital(0.99, 0), 3.9894, abs_tol=5e-5)
assert math.isclose(msq(0.3), 0.16684, abs_tol=5e-6) and math.isclose(msq(0.8), 0.26526, abs_tol=5e-6)
XS = np.linspace(-6, 6, 120001)
assert all(math.isclose(np.trapezoid([digital(t, x) for x in XS], XS), 1, rel_tol=1e-6) for t in TIMES)
TH = np.linspace(0, math.pi / 2, 20001)
assert math.isclose(np.trapezoid([msq(math.sin(u)) * math.cos(u) for u in TH[:-1]] + [1 / (2 * math.pi)],
                                 TH), 0.25, rel_tol=1e-9)
TOP = 0.995
assert math.isclose(msq(TOP), 1.594, abs_tol=5e-4)

ALT = ("Two panels. The first one shows three bell shaped bumps over x from -1 to 1, all centred at 0: for t = "
       "0.5 a low wide bump of height about 0.56, for t = 0.9 one of height about 1.26, and for t = 0.99 a tall "
       "thin spike of height about 4. The second one shows the curve 1 over (2 pi root of 1 minus t squared) over t "
       "from 0 to 1, with a dashed vertical line at t = 1. It starts at about 0.16, stays nearly flat until about t = "
       "0.6 and then shoots up to about 1.6 near t = 1. The area under it is shaded, and an arrow from the words area "
       "1/4 points into it.")


@figure("p6-mrep-digital", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def digital_figure(a, b):
    a.axes(-1, 1, 0, 4.2, xlabel="x", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[1, 2, 3, 4], over=0.06,
           origin=(-1, 0), zero="")
    spots = [(0.55, 0.5), (0.42, 1.0), (0.1, 3.8)]
    for t, color, n, at in zip(TIMES, ["series1", "series2", "series3"], [120, 120, 400], spots):
        a.curve(curve(lambda x, t=t: digital(t, x), -1, 1, n), color=color, width=0.8)
        a.label(at, f"t={t}", pos="above right" if t < 0.99 else "right", color=color, size="footnotesize")
    b.axes(0, 1, 0, 1.7, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5], over=0.06, zero="")
    pts = curve(msq, 0, TOP, 400)
    b.region([(0, 0)] + pts + [(TOP, 0)], color="series2", k=0.8)
    b.curve(pts, color="series2", width=0.8)
    b.path([(1, 0), (1, 1.7)], color="muted", width=0.4, dash="dashed")
    b.text((0.62, 0.75), "area $1/4$", size="footnotesize")
    b.arrow((0.62, 0.66), (0.55, 0.1), color="muted", width=0.4)
