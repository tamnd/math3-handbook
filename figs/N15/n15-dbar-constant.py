"""N15, Chapter 5, fig:dbar-constant. The bound (e^t - 1) pi / t^2 on the unit disc as a function of t.

The program finds the least value and compares it with the integral of |z|^2 over the disc.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def bound(t):
    return np.pi * np.expm1(t) / t ** 2


t = np.linspace(0.3, 4, 370001)
K = int(np.argmin(bound(t)))
T0, B0 = t[K], bound(t[K])
assert np.isclose(T0, 1.594, atol=5e-4) and np.isclose(B0, 4.851, atol=5e-4)
assert np.isclose(T0 * np.exp(T0), 2 * np.expm1(T0), atol=1e-3)
r = np.linspace(0, 1, 20001)
LEAST = 2 * np.pi * np.sum(((r[1:] + r[:-1]) / 2) ** 3) / 20000
assert np.isclose(LEAST, np.pi / 2) and B0 > 3 * LEAST

ALT = ("A chart over t from 0 to 4. A curve comes down from the upper left, has its lowest point at t = 1.594 with the "
       "height 4.851, marked by a dot and two dashed lines, and goes up again. A horizontal line lies below the "
       "curve at the height pi/2.")


@figure("n15-dbar-constant", size=(WIDE * 0.7, 2.3), aspect="auto", alt=ALT)
def constant(c):
    c.view(-0.75, 4.6, -1.5, 13.0)
    c.axes(0, 4, 0, 12.2, xlabel="t", ylabel="", xticks=(T0, 3), yticks=(np.pi / 2, B0, 10),
           xticklabels=("1.594", "3"), yticklabels=(r"$\pi/2$", "4.851", "10"), zero="0", over=0.25)
    x = np.concatenate([np.linspace(0.3, 1, 60), np.linspace(1.02, 4, 90)])
    c.path(np.column_stack([x, bound(x)]), color="accent", width=1.4)
    c.path([(T0, 0), (T0, B0), (0, B0)], color="muted", width=0.6, dash="dashed")
    c.path([(0, np.pi / 2), (4, np.pi / 2)], color="ink", width=1.0)
    c.point((T0, B0))
    c.label((1.75, 9.2), r"\frac{(e^t - 1) \pi}{t^2}", pos="center", color="accent")
