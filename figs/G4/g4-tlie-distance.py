"""G4, Chapter 7, fig:tlie-distance.

Two panels. The points p and q of S^2 have the latitude 45 degrees and the longitudes 0 and 90 degrees. (a) On the
sphere: the arc of the circle of latitude from p to q, of length (pi/2) cos 45 = pi/(2 sqrt 2), and the arc of the
great circle through p and q, of length arccos(p . q) = arccos(1/2) = pi/3. (b) The same two curves in the
stereographic chart phi_N(x, y, z) = (x, y)/(1 - z) from the north pole, with the round metric
4 (du^2 + dv^2)/(1 + u^2 + v^2)^2.

The program computes the four lengths by the polygon of 2000 sides: the two curves on the sphere in R^3, and their
images in the chart with the round metric. It checks that each length is pi/(2 sqrt 2) or pi/3 to 1e-6, and that the
Euclidean length in the chart of the great circle arc is larger than that of the arc of latitude.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, stereo_north
from mhb.figlib import FULL, figure

LAT = math.pi / 4
P, Q = sphere(0, LAT), sphere(math.pi / 2, LAT)
N = 2000
LATC = [sphere(t, LAT) for t in np.linspace(0, math.pi / 2, N + 1)]
W = math.acos(P @ Q)
GREAT = [(math.sin((1 - s) * W) * P + math.sin(s * W) * Q) / math.sin(W) for s in np.linspace(0, 1, N + 1)]


def length3(c):
    return sum(np.linalg.norm(c[i + 1] - c[i]) for i in range(len(c) - 1))


def length_round(c):
    total = 0.0
    for i in range(len(c) - 1):
        m = (c[i] + c[i + 1]) / 2
        total += 2 * np.linalg.norm(c[i + 1] - c[i]) / (1 + m @ m)
    return total


def length_flat(c):
    return sum(np.linalg.norm(c[i + 1] - c[i]) for i in range(len(c) - 1))


CL, CG = [stereo_north(p) for p in LATC], [stereo_north(p) for p in GREAT]
assert abs(W - math.pi / 3) < 1e-12
assert abs(length3(LATC) - math.pi / (2 * math.sqrt(2))) < 1e-6
assert abs(length3(GREAT) - math.pi / 3) < 1e-6
assert abs(length_round(CL) - math.pi / (2 * math.sqrt(2))) < 1e-6
assert abs(length_round(CG) - math.pi / 3) < 1e-6
assert length_flat(CG) > length_flat(CL)
R = math.tan(math.pi / 4 + LAT / 2)
assert all(abs(np.linalg.norm(c) - R) < 1e-9 for c in CL)
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere with two points in its upper half, joined by an arc of a horizontal "
       "circle and by a higher arc of a great circle. On the right, the same two points in a plane, joined by an "
       "arc of a circle about the origin and by an arc that bulges farther out from the origin.")


@figure("g4-tlie-distance", size=(FULL, 2.5), panels=2, view=(30, 25), share=False, alt=ALT)
def distance(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
    s.curve(np.array(LATC[::5]) * 1.006, color="series2", width=1.0)
    s.curve(np.array(GREAT[::5]) * 1.006, color="series1", width=1.0)
    s.dot(P * 1.01, r=0.035)
    s.dot(Q * 1.01, r=0.035)
    s.draw()
    a.label(P * 1.02, "p", pos="left", size="footnotesize")
    a.label(Q * 1.02, "q", pos="right", size="footnotesize")
    b.view(-0.5, 3.6, -0.5, 3.6)
    b.axes(-0.3, 3.3, -0.3, 3.3, xlabel="u", ylabel="v", xticks=(), yticks=())
    b.path(CL[::5], color="series2", width=1.0)
    b.path(CG[::5], color="series1", width=1.0)
    b.point(CL[0], label="p", pos="below")
    b.point(CL[-1], label="q", pos="left")
    b.point((0, 0), r=1.2)
