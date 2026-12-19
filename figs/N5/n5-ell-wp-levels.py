"""N5, Chapter 13, fig:ell-wp-levels.

Level curves of log|wp| for the lattice spanned by w1 = 1 and w2 = 0.4 + 1.1i, over the fundamental parallelogram
centred at 0, the set of s w1 + t w2 with |s|, |t| <= 1/2. The double pole sits at the centre, where the curves are
small closed loops; the two simple zeros z0 and -z0 are the centres of the other small loops. The three half periods,
where wp' = 0, are the saddle points of |wp| (marked hollow; the curves cross there only at their own level).

The method: wp is summed over the lattice points with max(|m|, |k|) <= 40, the terms of w and -w taken together, so
the error is below 0.01 on the parallelogram. The zeros come from Newton's method with wp', and the program checks that
they are opposite to each other modulo the lattice, that wp' vanishes at the half periods to 0.01, and that the values
at opposite points of the boundary agree.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W1, W2 = complex(1, 0), complex(0.4, 1.1)
N = 40
M, K = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1))
W = (M * W1 + K * W2).ravel()
W = W[W != 0]


def wp(z):
    return 1 / z ** 2 + np.sum(1 / (z - W) ** 2 - 1 / W ** 2)


def dwp(z):
    return -2 / z ** 3 - 2 * np.sum(1 / (z - W) ** 3)


def newton(z):
    for _ in range(40):
        z = z - wp(z) / dwp(z)
    return z


Z0 = newton(0.3 + 0.3j)
Z1 = newton(-0.3 - 0.3j)
assert abs(wp(Z0)) < 1e-9 and abs(Z0 + Z1) < 1e-9
for h in (W1 / 2, W2 / 2, (W1 + W2) / 2):
    assert abs(dwp(h)) < 1e-2
assert abs(wp(-W1 / 2 + 0.2 * W2) - wp(W1 / 2 + 0.2 * W2)) < 1e-2


def at(s, t):
    return s * W1 + t * W2


S = np.linspace(-0.5, 0.5, 121)
VAL = np.array([[math.log(abs(wp(at(s, t)))) if abs(at(s, t)) > 1e-9 else 50.0 for t in S] for s in S])
LEVELS = [-2, -1, 0, 0.6, 1.2, 1.6, 2, 2.5, 3, 4]


def contour(c):
    """The level curve VAL = c by marching squares, as polylines in the plane."""
    z = VAL - c
    pos = z >= 0
    n = len(S) - 1
    segs = []

    def cross(i, j, i2, j2):
        u = z[i, j] / (z[i, j] - z[i2, j2])
        s = S[i] + u * (S[i2] - S[i])
        t = S[j] + u * (S[j2] - S[j])
        w = at(s, t)
        return (w.real, w.imag)

    for i in range(n):
        for j in range(n):
            cs = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            cut = [k for k in range(4) if pos[cs[k]] != pos[cs[(k + 1) % 4]]]
            pts = [cross(*cs[k], *cs[(k + 1) % 4]) for k in cut]
            if len(pts) == 2:
                segs.append(pts)
            elif len(pts) == 4:
                segs.append(pts[:2])
                segs.append(pts[2:])
    return segs


CURVES = {c: contour(c) for c in LEVELS}

ALT = ("A slanted parallelogram filled with level curves. At its centre a dot marks the double pole, ringed by small "
       "closed curves. Two more dots, placed symmetrically about the centre, mark the two zeros, each ringed by small "
       "closed curves. Three hollow dots at the midpoints of two sides and at a corner mark the half periods, where "
       "curves of neighbouring loops pinch together.")


def pt(z):
    return (z.real, z.imag)


@figure("n5-ell-wp-levels", size=(FULL * 0.6, 2.6), alt=ALT)
def wp_levels(c):
    corners = [at(-0.5, -0.5), at(0.5, -0.5), at(0.5, 0.5), at(-0.5, 0.5)]
    c.view(-1.05, 1.05, -0.7, 0.7)
    c.region([pt(z) for z in corners], color="accent", edge="ink")
    for lev, segs in CURVES.items():
        for p, q in segs:
            c.segment(p, q, color="accent", width=0.5)
    n0 = len(c.items)
    c.point((0, 0), "0", pos="below")
    c.point(pt(Z0), "z_0", pos="right")
    c.point(pt(Z1), "-z_0", pos="left")
    for h, lab, ps in ((W1 / 2, r"\omega_1/2", "right"), (W2 / 2, r"\omega_2/2", "above"),
                       ((W1 + W2) / 2, r"\tfrac{\omega_1 + \omega_2}{2}", "above right")):
        c.point(pt(h), lab, pos=ps, hollow=True)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True  # the level curves run through the point labels
