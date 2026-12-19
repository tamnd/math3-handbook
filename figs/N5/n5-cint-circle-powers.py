"""N5, Chapter 3, fig:cint-circle-powers.

(a) The integrals of z^n over the unit circle for n = -3, ..., 3: the real parts are 0, and the imaginary part is
2 pi (about 6.283) for n = -1 and 0 otherwise. (b) The integral of z^n along the arc from 1 to e^{it}, as t runs from
0 to 2 pi: for n = 0, 1, 2 it is (e^{i(n+1)t} - 1)/(n + 1), a circle of radius 1/(n + 1) run n + 1 times, which ends
at 0; for n = -1 it is it, which ends at 2 pi i.

The method: the program computes the integrals by the trapezoid rule with 64 points, checks them against 2 pi i and
0, and checks the closed form of the partial integrals at a few values of t by a Riemann sum.
"""

import cmath
import math

from mhb.figlib import FULL, figure

NS = list(range(-3, 4))


def circle_integral(n, m=64):
    s = sum((cmath.exp(2j * math.pi * k / m)) ** n * 1j * cmath.exp(2j * math.pi * k / m) for k in range(m))
    return s * 2 * math.pi / m


VAL = {n: circle_integral(n) for n in NS}
for n in NS:
    assert abs(VAL[n].real) < 1e-12
    assert abs(VAL[n].imag - (2 * math.pi if n == -1 else 0)) < 1e-12
assert abs(VAL[-1].imag - 6.283) < 1e-3


def partial(n, t):
    return (cmath.exp(1j * (n + 1) * t) - 1) / (n + 1) if n != -1 else 1j * t


for n in (-1, 0, 1, 2):
    for t in (0.7, 2.0, 5.1):
        m = 4000
        s = sum(cmath.exp(1j * t * (k + 0.5) / m) ** n * 1j * cmath.exp(1j * t * (k + 0.5) / m) for k in range(m))
        assert abs(s * t / m - partial(n, t)) < 1e-6
COLORS = {0: "series1", 1: "series2", 2: "series3", -1: "series4"}
ALT = ("Two panels. Left: a stem plot over n from -3 to 3 of the imaginary part of the integral of z^n over the "
       "unit circle; all stems have height 0 except the one at n = -1, which has height 2 pi. Right: in the complex "
       "plane, three circles through 0 of radii 1, 1/2 and 1/3, traced by the partial integrals for n = 0, 1, 2, "
       "and a ray up the imaginary axis for n = -1, which leaves the picture on its way to 2 pi i.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cint-circle-powers", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def powers(a, b):
    a.view(-3.8, 3.9, -0.9, 7.6)
    halo_axes(a, -3.5, 3.5, 0, 7, xlabel="n", ylabel=r"\operatorname{Im}", xticks=NS, yticks=[2, 4, 6], zero="")
    for n in NS:
        h = VAL[n].imag
        if h > 0.1:
            a.segment((n, 0), (n, h), color="series1", width=1.2)
        a.point((n, h), color="series1")
    a.label((-1, 2 * math.pi), r"2\pi", pos="left")
    a.caption = r"$\operatorname{Im} \oint z^n \, dz$"
    b.view(-2.5, 0.9, -1.25, 1.65)
    halo_axes(b, -2.3, 0.6, -1.15, 1.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, -1],
           yticks=[-1, 1], zero="")
    for n in (0, 1, 2):
        pts = [partial(n, 2 * math.pi * k / 400) for k in range(401)]
        b.curve([(p.real, p.imag) for p in pts], color=COLORS[n])
        r = 1 / (n + 1)
        spot = {0: ((-2, 0), "above left"), 1: ((-r, r), "above"), 2: ((-r, 0), "above")}[n]
        b.label(spot[0], f"n = {n}", pos=spot[1], size="footnotesize", color=COLORS[n])
    b.arrow((0, 0), (0, 1.55), color=COLORS[-1], width=1.2)
    b.label((0, 1.45), r"n = -1, \text{ to } 2\pi i", pos="right", size="footnotesize", color=COLORS[-1])
    b.caption = r"$\int_0^t z^n \, dz$ along the arc"
