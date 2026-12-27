"""T4, Chapter 12, fig:bsdm-upper-half-plane.

A fundamental domain D of Gamma_0(11) in the upper half-plane: the fundamental domain F of SL_2(Z), cut off at
Im tau = 1.75 and shaded darker, and its 11 images ST^j F, tau -> -1/(tau + j), for -5 <= j <= 5. The images
crowd toward the cusp 0; F runs up toward the cusp infinity.

The method: the program samples the boundary of F (the two lines Re tau = -1/2 and 1/2 and the arc |tau| = 1)
and maps it by each ST^j. It checks that the twelve matrices I and ST^j have twelve different bottom rows
modulo 11, so they represent the twelve cosets of Gamma_0(11), and that every piece lies in the strip
|Re tau| <= 1/2. Every image ST^j F touches 0, the image of infinity.
"""

import math

from mhb.figlib import WIDE, figure

TOP = 1.75
RHO = complex(-0.5, math.sqrt(3) / 2)


def boundary(n=80):
    """The boundary of F cut at Im tau = TOP, counterclockwise, as complex numbers."""
    pts = [complex(-0.5, TOP - (TOP - RHO.imag) * k / n) for k in range(n)]
    pts += [complex(math.cos(t), math.sin(t)) for t in
            (math.radians(120 - 60 * k / (2 * n)) for k in range(2 * n))]
    pts += [complex(0.5, RHO.imag + (TOP - RHO.imag) * k / n) for k in range(n + 1)]
    pts += [complex(0.5 - k / n, TOP) for k in range(1, n)]
    return pts


def st(j, z):
    return -1 / (z + j)


ROWS = {(0, 1)} | {(1, j % 11) for j in range(-5, 6)}
assert len(ROWS) == 12
F = boundary()
PIECES = {j: [st(j, z) for z in F] for j in range(-5, 6)}
assert all(abs(z.real) <= 0.5 + 1e-9 for zs in PIECES.values() for z in zs)
assert all(z.imag > 0 for zs in PIECES.values() for z in zs)
assert abs(st(0, 1j) - 1j) < 1e-12 and abs(st(1, RHO) - RHO) < 1e-12
# The top of F, near the cusp infinity, goes to points near 0.
assert all(abs(st(j, complex(0, 1e6))) < 1e-5 for j in range(-5, 6))

ALT = ("The upper half-plane from Re tau = -0.6 to 0.6. A darker tall piece, the region above the unit circle "
       "between Re tau = -1/2 and 1/2, is cut at the top and labelled F. Below it, inside the unit circle, eleven "
       "lighter curved pieces lie around a white disc that touches the real axis at 0; they get smaller toward 0. "
       "The largest piece, just below F, is labelled SF.")


@figure("t4-bsdm-upper-half-plane", size=(WIDE, 3.3), aspect="equal", alt=ALT)
def upper_half_plane(c):
    c.view(-0.75, 0.75, -0.13, 1.95)
    c.path([(-0.68, 0), (0.68, 0)], color="ink", width=0.5, arrow="->")
    for x, lab in ((-0.5, "-1/2"), (0.5, "1/2")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), lab, pos="below", size="footnotesize")
    c.region([(z.real, z.imag) for z in F], color="accent", k=0.55, edge="accent", width=0.7)
    for j, zs in PIECES.items():
        c.region([(z.real, z.imag) for z in zs], color="accent", k=0.88, edge="accent", width=0.4)
    c.path([(-0.5, TOP), (-0.5, 1.9)], color="accent", width=0.5, dash="dotted")
    c.path([(0.5, TOP), (0.5, 1.9)], color="accent", width=0.5, dash="dotted")
    c.label((0, 1.35), "F", pos="center")
    c.label((0, 0.62), "SF", pos="center", size="small")
    c.point((0, 0), "0", pos="below", r=1.4)
    c.text((0.0, 1.9), "to the cusp at infinity", pos="above", size="footnotesize", color="muted")
