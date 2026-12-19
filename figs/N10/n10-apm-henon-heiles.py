"""N10, Chapter 12, fig:apm-henon-heiles. The Poincare section of the Henon-Heiles system at the energy E = 1/8.

H = (p_x^2 + p_y^2)/2 + (x^2 + y^2)/2 + x^2 y - y^3/3. The section is the plane x = 0 crossed with p_x > 0, with
the coordinates (y, p_y); its points have p_y^2 + y^2 - 2 y^3/3 <= 2E, inside the closed curve drawn. The program
starts 29 orbits on the section, 16 on the line p_y = 0, 8 on the line y = 0 and 5 inside islands, follows each for 1500 crossings by
the classical Runge-Kutta method with step 0.04, and finds each crossing by one Runge-Kutta step with x as the
variable (apmkit.hh_section). Next to each start it follows a second orbit 1e-8 away; an orbit is regular when the
two are still within 1e-4 of each other after the run, and chaotic otherwise. The cells of a grid of 115 by 104
that the regular orbits visit are dark, those of the chaotic ones light. The program checks that the energy is kept
to 1e-5 at every crossing, that 10 of the 29 orbits are chaotic, and that the chaotic ones cover more than 0.45 of the
cells inside the curve.
"""

import math

import numpy as np

from apmkit import hh_section
from chaokit import draw_cells

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks

E = 1 / 8
X0, X1, Y0, Y1, NX, NY = -0.45, 0.7, -0.52, 0.52, 115, 104


def start(y, py):
    return [0.0, y, math.sqrt(2 * E - py * py - y * y + 2 * y ** 3 / 3), py]


STARTS = [start(y, 0.0) for y in np.linspace(-0.38, 0.62, 16)] + \
         [start(0.0, py) for py in np.linspace(-0.45, 0.45, 8)] + \
         [start(0.03, py) for py in (-0.25, -0.22, 0.22, 0.25)] + [start(-0.41, 0.0)]
TWINS = [[z[0], z[1] + 1e-8, math.sqrt(2 * E - z[3] ** 2 - (z[1] + 1e-8) ** 2 + 2 * (z[1] + 1e-8) ** 3 / 3), z[3]]
         for z in STARTS]
SEC, DRIFT = hh_section(np.array(STARTS + TWINS).T, 0.04, 1500)
assert DRIFT < 1e-5
M = len(STARTS)
CHAOTIC = [max(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(SEC[k][-20:], SEC[k + M][-20:])) > 1e-4
           for k in range(M)]
assert sum(CHAOTIC) == 10


def grid(pts):
    out = set()
    for y, py in pts:
        i, j = int((y - X0) / (X1 - X0) * NX), int((py - Y0) / (Y1 - Y0) * NY)
        if 0 <= i < NX and 0 <= j < NY:
            out.add((i, j))
    return out


REG = set().union(*(grid(SEC[k]) for k in range(M) if not CHAOTIC[k]))
CHA = set().union(*(grid(SEC[k]) for k in range(M) if CHAOTIC[k])) - REG


def inside(i, j):
    y, py = X0 + (i + 0.5) * (X1 - X0) / NX, Y0 + (j + 0.5) * (Y1 - Y0) / NY
    return py * py + y * y - 2 * y ** 3 / 3 < 2 * E


INSIDE = sum(inside(i, j) for i in range(NX) for j in range(NY))
assert len(CHA) > 0.45 * INSIDE

# the boundary p_y^2 = 2E - y^2 + 2y^3/3, between the two roots of the right side in [-0.5, 1]
ROOTS = sorted(r.real for r in np.roots([2 / 3, -1, 0, 2 * E]) if abs(r.imag) < 1e-12 and -1 < r.real < 1)
YS = np.linspace(ROOTS[0], ROOTS[1], 400)
PY = np.sqrt(np.maximum(0, 2 * E - YS ** 2 + 2 * YS ** 3 / 3))
EDGE = list(zip(YS, PY)) + list(zip(YS[::-1], -PY[::-1]))

ALT = ("An egg-shaped region of the (y, p_y) plane, from y = -0.43 to y = 0.67 and p_y from -0.5 to 0.5, edged in "
       "the accent. Dark closed loops form islands: one large island around (0.3, 0), two smaller ones above and "
       "below near y = 0, a thin arc near the left edge and a few tiny ones. A light speckled zone fills most of "
       "the space between the islands and the edge.")


@figure("n10-apm-henon-heiles", size=(FULL, 2.6), aspect="equal", alt=ALT)
def henon_heiles(c):
    c.view(X0 - 0.16, X1 + 0.08, Y0 - 0.12, Y1 + 0.08)
    draw_cells(c, CHA, X0, X1, Y0, Y1, NX, NY, color="ink", k=0.78)
    draw_cells(c, REG, X0, X1, Y0, Y1, NX, NY, color="ink", k=0.25)
    c.path(EDGE, color="accent", closed=True, width=style.VECTOR)
    c.axes(X0, X1 - 0.02, Y0, Y1 - 0.02, xticks=[-0.4, 0, 0.4], yticks=[-0.4, 0, 0.4], xlabel="y", ylabel="p_y",
           origin=(X0, Y0), zero="", over=0.05)
    halo_ticks(c)
