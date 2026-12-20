"""T4, Chapter 10, fig:cmul-opening.

Two lattices with extra symmetry. Left: the 21 points of Z[i] in the disc |z| <= 2.3, and the quarter turn
z -> iz, drawn as an arc from 2 + i to -1 + 2i. Right: the 19 points of Z[omega] in the same disc, and the turn
z -> omega z by 120 degrees, drawn as an arc from 2 to 2 omega.

The method: the program lists the lattice points in the disc, counts them, and checks that i and omega carry
each list onto itself and send 2 + i to -1 + 2i and 2 to 2 omega.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R = 2.3
OMEGA = complex(-0.5, math.sqrt(3) / 2)


def disc(gen):
    """The points m + n gen with |m + n gen| <= R."""
    out = []
    for m in range(-4, 5):
        for n in range(-4, 5):
            z = m + n * gen
            if abs(z) <= R + 1e-9:
                out.append(z)
    return out


GAUSS = disc(1j)
EISEN = disc(OMEGA)
assert len(GAUSS) == 21 and len(EISEN) == 19


def same(a, b):
    return all(min(abs(z - w) for w in b) < 1e-9 for z in a)


assert same([1j * z for z in GAUSS], GAUSS)
assert same([OMEGA * z for z in EISEN], EISEN)
assert abs(1j * (2 + 1j) - (-1 + 2j)) < 1e-12
assert abs(OMEGA * 2 - 2 * OMEGA) < 1e-12 and abs(abs(2 * OMEGA) - 2) < 1e-12

ALT = ("Two panels of dots inside a dashed circle. Left: 21 dots of the square lattice, with a curved arrow "
       "turning the dot 2 + i a quarter turn to the dot -1 + 2i. Right: 19 dots of the triangular lattice, with "
       "a curved arrow turning the dot 2 by 120 degrees to the dot 2 omega.")


def turn(c, z, w):
    """The arc of radius |z| from z counterclockwise to w, with an arrow at the end."""
    r = abs(z)
    a0, a1 = cmath.phase(z), cmath.phase(w)
    if a1 < a0:
        a1 += 2 * math.pi
    pts = [(r * math.cos(a0 + (a1 - a0) * t / 40), r * math.sin(a0 + (a1 - a0) * t / 40)) for t in range(41)]
    c.path(pts, color="series2", arrow="->")


@figure("t4-cmul-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    for c, pts, z, w, lz, lw, title in (
            (a, GAUSS, 2 + 1j, -1 + 2j, "2 + i", "-1 + 2i", r"$\mathbb{Z}[i]$"),
            (b, EISEN, 2 + 0j, 2 * OMEGA, "2", r"2\omega", r"$\mathbb{Z}[\omega]$")):
        c.view(-2.7, 2.7, -2.6, 2.6)
        c.circle((0, 0), R, color="muted", dash="dashed", width=0.5)
        for p in pts:
            c.point((p.real, p.imag), color="series1")
        c.point((0, 0), color="ink")
        turn(c, z * 0.82, w * 0.82)
        c.label((z.real, z.imag), lz, pos="right")
        c.label((w.real, w.imag), lw, pos="below left")
        c.caption = title
