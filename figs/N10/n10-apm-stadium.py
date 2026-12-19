"""N10, Chapter 12, fig:apm-stadium. The billiard in the stadium of Bunimovich: two half circles of radius 1 joined by
two segments of length 2.

(a) The table and the first 30 chords of the orbit that leaves the point (1.5, -0.87) at s = 0.5 (arc length from
(1, -1), counterclockwise, as in the Go type Stadium) at the angle 1.0 to the tangent (apmkit.stadium_bounce). (b)
The phase cylinder (s, p), p = -cos alpha, with the cells of a grid of 120 by 40 that the same orbit visits in 20000
bounces (apmkit.stadium_bounce puts each new point back on its arc, against rounding). The program checks that every
bounce point lies on the boundary to 1e-12 and that the orbit visits more than 97 per cent of the cells: no invariant curves fence it in, unlike in the ellipse.
"""

import math

import numpy as np

from apmkit import stadium_arclength, stadium_bounce
from chaokit import draw_cells

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks

L, R = 1.0, 1.0
PER = 4 * L + 2 * math.pi * R
S0, AL = 0.5, 1.0


def piece(s):
    arc = math.pi * R
    if s < arc:
        f = -math.pi / 2 + s / R
        return np.array([L + R * math.cos(f), R * math.sin(f)]), np.array([-math.sin(f), math.cos(f)])
    if s < arc + 2 * L:
        return np.array([L - (s - arc), R]), np.array([-1.0, 0.0])
    if s < 2 * arc + 2 * L:
        f = math.pi / 2 + (s - arc - 2 * L) / R
        return np.array([-L + R * math.cos(f), R * math.sin(f)]), np.array([-math.sin(f), math.cos(f)])
    return np.array([-L + (s - 2 * arc - 2 * L), -R]), np.array([1.0, 0.0])


def on_boundary(x):
    if abs(x[0]) <= L:
        return abs(abs(x[1]) - R)
    return abs(math.hypot(abs(x[0]) - L, x[1]) - R)


x, tg = piece(S0)
v = np.array([math.cos(AL) * tg[0] - math.sin(AL) * tg[1], math.sin(AL) * tg[0] + math.cos(AL) * tg[1]])
PTS, SP = [x], []
for k in range(20000):
    s = stadium_arclength(L, R, x)
    SP.append((s, -float(np.dot(v, piece(s)[1]))))
    x, v = stadium_bounce(L, R, x, v)
    assert abs(np.linalg.norm(v) - 1) < 1e-12 and on_boundary(x) < 1e-12
    if k < 30:
        PTS.append(x)
SP = np.array(SP)
NX, NY = 120, 40
CELLS = set(zip(np.minimum((SP[:, 0] / PER * NX).astype(int), NX - 1).tolist(),
                np.minimum(((SP[:, 1] + 1) / 2 * NY).astype(int), NY - 1).tolist()))
assert len(CELLS) > 0.97 * NX * NY

ALT = ("(a) A stadium, a rectangle with half discs on its short sides, crossed by thirty accent chords that go in "
       "all directions with no pattern. (b) A rectangle, s from 0 to 10.28 across and p from -1 to 1 up, almost "
       "evenly filled with grey cells, with a few small gaps.")


@figure("n10-apm-stadium", size=(FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def stadium(a, b):
    a.view(-2.1, 2.1, -1.1, 1.1)
    ss = np.linspace(0, PER, 300, endpoint=False)
    a.path([tuple(piece(s)[0]) for s in ss], color="ink", closed=True, width=style.CURVE)
    a.path([tuple(p) for p in PTS], color="accent", width=style.CONSTR)
    a.point(tuple(PTS[0]), r=1.6)
    b.view(-0.9, PER + 0.6, -1.4, 1.35)
    draw_cells(b, CELLS, 0, PER, -1, 1, NX, NY, color="ink", k=0.55)
    b.axes(0, PER + 0.1, -1.05, 1.05, xticks=[0, PER], xticklabels=["0", "10.28"], yticks=[-1, 0, 1],
           xlabel="s", ylabel="p", zero="", origin=(0, -1.05), over=0.2)
    halo_ticks(b)
