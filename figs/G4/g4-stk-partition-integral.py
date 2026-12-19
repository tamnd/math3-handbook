"""G4, Chapter 9, fig:stk-partition-integral.

Three panels. (a) The unit sphere shaded by rho_N = 1 - h(z + 1/2), where h(x) = e(x)/(e(x) + e(1 - x)) with
e(x) = exp(-1/x) for x > 0 and 0 otherwise: dark where rho_N = 1 (z <= -1/2), white where rho_N = 0 (z >= 1/2),
with the circles z = -1/2 and z = 1/2. (b) The chart phi_N(x, y, z) = (x, y)/(1 - z), with z = (r^2 - 1)/(r^2 + 1) at
the radius r = |(u, v)|. The size of the integrand rho_N 4/(1 + r^2)^2 of rho_N omega is drawn as a shading by rings,
and its support is the disc r <= sqrt 3, drawn dashed. (c) The radial integrand r rho_N 4/(1 + r^2)^2 against r, with
the area under it shaded; 2 pi times this area is the part of rho_N omega.

The program checks that rho_N is 1 for r <= 1/sqrt 3 and 0 for r >= sqrt 3, that 2 pi times the area of (c) is
2 pi by Simpson's rule, and that the whole integrand without rho_N has the area 4 pi on [0, infinity) (computed as
4 pi r^2/(1 + r^2) at a large r plus the tail), so the south part, equal by symmetry, makes up the rest.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure


def e(x):
    return math.exp(-1 / x) if x > 0 else 0.0


def h(x):
    return e(x) / (e(x) + e(1 - x))


def rho_n(z):
    return 1 - h(z + 0.5)


def z_of_r(r):
    return (r * r - 1) / (r * r + 1)


def dens(r):
    return rho_n(z_of_r(r)) * 4 / (1 + r * r) ** 2


def radial(r):
    return r * dens(r)


assert rho_n(z_of_r(1 / math.sqrt(3))) == 1 and rho_n(z_of_r(math.sqrt(3))) == 0
RS = np.linspace(0, math.sqrt(3), 4001)
W = np.ones_like(RS)
W[1:-1:2], W[2:-1:2] = 4, 2
PART = float(np.sum(W * np.array([radial(r) for r in RS])) * (RS[1] - RS[0]) / 3)
assert abs(2 * math.pi * PART - 2 * math.pi) < 1e-6
assert abs(4 * math.pi * 1e6 / (1 + 1e6) - 4 * math.pi) < 1e-4
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 28, 16)
ALT = ("Three panels. On the left, a sphere shaded dark on its lower part, white on its upper part, with a band of "
       "changing shade between two circles. In the middle, a disc shaded by rings, darkest at the centre and "
       "fading to nothing at a dashed circle. On the right, a hump-shaped graph that starts at zero, rises and "
       "falls back to zero, with the area under it shaded.")


SIZE, RATIOS = (FULL, 2.1), (1, 1, 1.25)


@figure("g4-stk-partition-integral", size=SIZE, panels=3, ratios=RATIOS, view=(-60, 22), share=False, alt=ALT)
def partition(a, b, c):
    s = Scene(a)
    m, n = SPH.shape[0] - 1, SPH.shape[1] - 1
    for i in range(m):
        for j in range(n):
            q = np.array([SPH[i, j], SPH[i + 1, j], SPH[i + 1, j + 1], SPH[i, j + 1]])
            w = rho_n(float(q.mean(axis=0)[2]))
            s.items.append((s.depth(q.mean(axis=0)), "face", (q, f"series1!{int(6 + 60 * w)}", "muted", 0.05, None)))
    for z in (-0.5, 0.5):
        rr = math.sqrt(1 - z * z)
        s.curve([np.array([rr * math.cos(t), rr * math.sin(t), z]) for t in np.linspace(0, 2 * math.pi, 73)],
                color="ink", width=0.6, bias=0.02)
    s.draw()
    b.view(-2.1, 2.1, -2.1, 2.1)
    edges = np.linspace(0, math.sqrt(3), 25)
    for r0, r1 in zip(edges[:-1], edges[1:]):
        w = dens(0.5 * (r0 + r1)) / 4
        ts = np.linspace(0, 2 * math.pi, 90)
        ring = [(r1 * math.cos(t), r1 * math.sin(t)) for t in ts] + [(r0 * math.cos(t), r0 * math.sin(t)) for t in ts[::-1]]
        b.path(ring, color=None, closed=True, fill=f"series1!{int(3 + 75 * w)}")
    b.path([(math.sqrt(3) * math.cos(t), math.sqrt(3) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)],
           color="ink", width=0.6, dash="dashed")
    b.label((math.sqrt(3) * 0.71, -math.sqrt(3) * 0.71), r"r = \sqrt{3}", pos="below right", gap=2.0,
            size="footnotesize")
    c.axes(0, 2.2, 0, 1.6, xlabel="r", ylabel="", xticks=(1, math.sqrt(3)), yticks=(1,),
           xticklabels=("1", r"\sqrt{3}"), yticklabels=("1",))
    xs = np.linspace(0, 2.0, 200)
    c.region([(0, 0)] + [(x, radial(x)) for x in xs] + [(2.0, 0)], color="series1")
    c.path([(x, radial(x)) for x in xs], color="series1", width=1.0)
