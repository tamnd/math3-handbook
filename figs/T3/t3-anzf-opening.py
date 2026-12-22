"""T3, Chapter 2, fig:anzf-opening. The height log|zeta(sigma + it)| over -1 <= sigma <= 2, 0 <= t <= 40.

The value is computed on a grid with the finite sum of thm:anzf-zeta-em, and the bands of a contour plot show it: a
band is darker when the height is lower. The program checks that the zeros on the line sigma = 1/2 with t <= 40 are six
and that each of them lies in the darkest band."""

import math

import numpy as np

from mhb.figlib import FULL, figure, mpl

from _anzf import zeros, zeta

LEVELS = [-9, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 9]
S = np.linspace(-1, 2, 121)
T = np.linspace(0, 40, 801)
H = np.array([np.log(np.abs(zeta(s + 1e-9 + 1j * T))) for s in S])
ZEROS = zeros(1, 40)
assert len(ZEROS) == 6 and abs(ZEROS[0] - 14.134725) < 1e-6
assert all(np.log(np.abs(zeta([0.5 + 1j * g])))[0] < LEVELS[1] for g in ZEROS)
assert -9 < H.min() and abs(H[0, -1] - 1.5 * math.log(40 / (2 * math.pi))) < 0.6

ALT = ("A map of a long strip, with t from 0 to 40 to the right and sigma from -1 to 2 upwards. The lower edge is light "
       "for large t, and the upper part has a middle grey. Six dark spots lie on the dotted middle line sigma = 1/2, at "
       "t = 14.1, 21.0, 25.0, 30.4, 32.9 and 37.6. At the left edge there is a light spot at sigma = 1.")


@figure("t3-anzf-opening", size=(FULL, 1.75), backend="mpl", alt=ALT)
def opening(fig):
    ax = fig.add_subplot()
    dark = np.array([int(mpl.accent()[i:i + 2], 16) / 255 for i in (1, 3, 5)]) * 0.55
    k = len(LEVELS) - 1
    colors = [tuple(dark + (1 - dark) * (j / (k - 1)) ** 0.8) for j in range(k)]
    ax.contourf(T, S, H, levels=LEVELS, colors=colors)
    for y, style in ((0, "--"), (1, "--"), (0.5, ":")):
        ax.plot([0, 40], [y, y], color="black", linewidth=0.7, linestyle=style)
    ax.set_xticks([0, 10, 20, 30, 40])
    ax.set_yticks([-1, 0, 0.5, 1, 2])
    ax.set_yticklabels(["$-1$", "$0$", r"$\frac{1}{2}$", "$1$", "$2$"])
    ax.set_xlabel("$t$")
    ax.set_ylabel(r"$\sigma$", rotation=0, labelpad=7)
