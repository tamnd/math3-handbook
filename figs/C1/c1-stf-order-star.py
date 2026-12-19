"""C1, Chapter 12, fig:stf-order-star. Order stars: the set A+ = {z : |R(z)| > |e^z|} (shaded) for (a) the trapezoidal
rule, order 2, and (b) the classical RK4, order 4. Near 0, R(z) e^{-z} = 1 + C z^{p+1} + ..., so 2(p + 1) sectors
meet at 0, shaded and white in turn: 6 for the trapezoidal rule, 10 for RK4. For the trapezoidal rule the imaginary
axis is part of the boundary, so A+ never crosses it, and the one bounded shaded finger in the right half plane holds
the pole z = 2. For RK4, |R(iy)| > 1 when |y| > 2 sqrt 2, so A+ crosses the imaginary axis: RK4 is not A-stable. The
program counts the sign changes of |R e^{-z}| - 1 on the circle |z| = 0.05 (6 and 10), checks |R(iy)| = 1 for the
trapezoidal rule to 1e-12, and checks |R(3i)| > 1 for RK4."""

import math

import numpy as np

from _stf import RK4, TRAPEZOID, draw_boundary, fill_regions, grid, stab
from mhb.figlib import WIDE, figure

W = (-4.0, 4.0, -4.0, 4.0)
XS, YS, Z = grid(*W, 500, 500)
GS, NS = [], []
for tab in (TRAPEZOID, RK4):
    GS.append(-(np.log(np.abs(stab(tab, Z))) - Z.real))
    zc = 0.05 * np.exp(1j * np.linspace(0, 2 * math.pi, 4001)[:-1] + 0.01j)
    v = np.log(np.abs(stab(tab, zc))) - zc.real
    NS.append(int(np.sum(np.sign(v) != np.sign(np.roll(v, 1)))))
assert NS == [6, 10], NS
y = np.linspace(-30, 30, 601)
assert np.abs(np.abs(stab(TRAPEZOID, 1j * y)) - 1).max() < 1e-12
assert abs(stab(RK4, np.array([3j]))[0]) > 1
x = np.linspace(2.3, 2.5, 20001)
assert abs(x[np.argmin(np.abs(np.log(np.abs(stab(TRAPEZOID, x))) - x))] - 2.3994) < 1e-3

ALT = ("Two panels of the complex plane from -4 to 4 each way, with the set where |R(z)| > |e^z| shaded. Panel (a), "
       "the trapezoidal rule: the left half plane is shaded except one white petal along the negative real axis "
       "from 0 to -2.4, and the right half plane is white except one shaded petal along the positive real axis from "
       "0 to 2.4, around the pole 2. With the four quarter parts, six sectors meet at 0. The imaginary axis is the "
       "border, and nothing shaded crosses it. Panel (b), RK4: the plane is shaded except a white sector that opens "
       "to the right and four white petals at 0, two near the imaginary axis reaching about 2.8 up and down and two "
       "smaller ones to the left. Ten sectors meet at 0, and the shaded set crosses the imaginary axis above 2.8 and "
       "below -2.8.")


@figure("c1-stf-order-star", size=(WIDE, 2.3), panels=2, aspect="equal", alt=ALT)
def plot(a, b):
    for c, G, name, n in ((a, GS[0], "trapezoidal rule", NS[0]), (b, GS[1], "RK4", NS[1])):
        c.axes(*W, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=[-2, 2], yticks=[-2, 2],
               over=0.2, zero="")
        # The boundary runs through the tick labels on the real axis, and in (b) through the label -2 on the
        # imaginary axis.
        for it in c.items:
            if it["kind"] == "label" and (it["pos"] == "below" or (c is b and it["text"] == "$-2$")):
                it["halo"] = True
        fill_regions(c, XS, YS, G, color="accent", k=0.8)
        draw_boundary(c, XS, YS, G, color="accent", width=0.7)
        c.path([(W[0], 0), (W[1], 0)], color="ink", width=0.4)
        c.path([(0, W[2]), (0, W[3])], color="ink", width=0.4)
        c.caption = f"{name}, {n} sectors"
