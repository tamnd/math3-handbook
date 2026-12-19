"""N5, Chapter 7, fig:argp-nyquist.

The image of the imaginary axis z = iy under two cubics. Panel (a): p(z) = z^3 + 2z^2 + 2z + 1 = (z + 1)(z^2 + z +
1), whose zeros -1 and (-1 +- i sqrt 3)/2 all lie in the left half plane. Panel (b): q(z) = z^3 + z^2 + z + 2, with one
zero in the left half plane and two in the right. As y runs from -infinity to infinity, the argument of p(iy) grows
by 3 pi, and that of q(iy) by pi(1 - 2) = -pi. Each panel shows y in [-1.6, 1.6].

The method: the program finds the zeros with numpy, checks their half planes, and adds the changes of argument of
p(iy) and q(iy) over y in [-1000, 1000], where the remaining change is below 0.01.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

P = [1, 2, 2, 1]
Q = [1, 1, 1, 2]
assert all(z.real < 0 for z in np.roots(P))
assert sorted(z.real > 0 for z in np.roots(Q)) == [False, True, True]


def change(c):
    ys = np.concatenate([-np.logspace(3, -3, 3000), [0], np.logspace(-3, 3, 3000)])
    w = [np.polyval(c, 1j * y) for y in ys]
    return sum(cmath.phase(w[k + 1] / w[k]) for k in range(len(w) - 1))


assert abs(change(P) - 3 * math.pi) < 0.01 and abs(change(Q) + math.pi) < 0.01
YS = [-1.6 + 3.2 * k / 400 for k in range(401)]
ALT = ("Two panels. On the left, a curve that starts in the lower left, passes to the right of the origin through "
       "1 on the real axis, and leaves in the upper left, going around the origin counterclockwise. On the right, a "
       "curve that comes from the lower left, makes a small loop near 2 on the real axis and leaves at the upper "
       "left, so that it passes the origin clockwise.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-argp-nyquist", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def nyquist(a, b):
    for c, coef, name in ((a, P, "p"), (b, Q, "q")):
        ws = [np.polyval(coef, 1j * y) for y in YS]
        c.view(-4.6, 3.4, -3.0, 3.0)
        halo_axes(c, -4.3, 3.0, -2.8, 2.8, xlabel="u", ylabel="v", xticks=[-4, -2, 2], yticks=[-2, 2], over=0.1)
        c.curve([(w.real, w.imag) for w in ws if abs(w.imag) < 2.9 and w.real > -4.5], color="accent", width=0.9)
        k = 300
        c.arrow((ws[k].real, ws[k].imag), (ws[k + 6].real, ws[k + 6].imag), color="accent")
        c.point((0, 0), color="ink", r=1.5)
    a.caption = "$p(iy)$, all zeros in the left half plane"
    b.caption = "$q(iy)$, two zeros in the right half plane"
