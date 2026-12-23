"""G8, Chapter 7, fig:svar-cut-ellipsoid.

The ellipsoid with the half axes 1, 1.2, 1.5 and the point p = (0.7821, 0.5127, 0.6804), as in fig:jac-conjugate. The angle of a direction is 0
for the horizontal tangent vector that points east and pi/2 for the one that points up, as in examples/G8/jacobi. For the directions a between A1 = 1.7209 and A2 = 4.8625 the program follows the solutions (b, c) of
F(a, c) = F(b, c), b != a, where F(a, t) is the geodesic with the direction a, by Newton's method from a = 3.1416, b = 0.3003, c = 3.50988, in
steps of 0.0349. The geodesics are computed by the method of Runge and Kutta with 160 steps. The cut distance of b is the same c.

The first conjugate points are computed for 720 directions with the step 0.01. The program checks that a + b = 3.4419 modulo 2 pi, that c is less than
the distance rho to the first conjugate point in both directions, the values of c at 0, pi/2, pi and 3 pi/2, and c -> rho at both ends.
(a) The cut points (thick), the conjugate locus, and the two geodesics to the cut point of a = 3.1416, seen from -p. (b) c and rho.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rcurkit import Plot
from g8svarkit import draw_curve, flow
from mhb.figlib import FULL, figure

AXES = (1.0, 1.2, 1.5)
P = ellipsoid(1.1, 0.5, AXES)
N = P / np.array(AXES) ** 2
N = N / np.linalg.norm(N)
E1 = np.array([-N[1], N[0], 0]) / math.hypot(N[0], N[1])
E2 = np.cross(N, E1)
A1, A2, SUM, TWO = 1.7209, 4.8625, 3.4419, 2 * math.pi


def dirs(angles):
    return np.outer(np.cos(angles), E1) + np.outer(np.sin(angles), E2)


def ends(angles, t, n=160):
    """The points and the velocities at the time t, for all angles at once."""
    y = flow(AXES, P, dirs(np.array(angles, float)), n, t / n)[-1]
    return y[:, :3], y[:, 3:6]


def solve(a, b, c):
    """The solution (b, c) of F(a, c) = F(b, c) near the given one."""
    for _ in range(30):
        x, v = ends((a, b, b + 1e-5, b - 1e-5), c)
        J = np.column_stack([-(x[2] - x[3]) / 2e-5, v[0] - v[1]])
        d = np.linalg.lstsq(J, x[1] - x[0], rcond=None)[0]
        b, c = b + d[0], c + d[1]
        if abs(d).max() < 1e-9:
            assert np.linalg.norm(x[1] - x[0]) < 1e-7
            return b, c
    raise RuntimeError(f"no solution at {a}")


M = 720
ALPHA = TWO * np.arange(M) / M
HIST = flow(AXES, P, dirs(ALPHA), 500, 0.01)
RHO, LOCUS = np.zeros(M), np.zeros((M, 3))
for i in range(M):
    f = HIST[:, i, 6]
    j = next(j for j in range(1, len(f)) if f[j] <= 0)
    s = f[j - 1] / (f[j - 1] - f[j])
    RHO[i] = (j - 1 + s) * 0.01
    LOCUS[i] = (1 - s) * HIST[j - 1, i, :3] + s * HIST[j, i, :3]


def rho(a):
    return float(np.interp(a % TWO, np.append(ALPHA, TWO), np.append(RHO, RHO[0])))


START = (math.pi, 0.3003, 3.50988)
PAIRS = {}
for way in (-1, 1):
    a, b, c = START
    while A1 + 0.05 < a < A2 - 0.05:
        b, c = solve(a, b, c)
        PAIRS[a] = (b, c)
        a, b = a + way * math.pi / 90, b - way * math.pi / 90
DIST = sorted([(a % TWO, c) for a, (_, c) in PAIRS.items()] + [(b % TWO, c) for b, c in PAIRS.values()]
              + [(A1, rho(A1)), (A2, rho(A2))])
for a, (b, c) in PAIRS.items():
    d = (a + b - SUM) % TWO
    assert min(d, TWO - d) < 2e-4 and c < rho(a) and c < rho(b)
for a, c in ((0.0, 3.59799), (math.pi / 2, 2.93808), (math.pi, 3.50988), (3 * math.pi / 2, 3.46290)):
    got = float(np.interp(a, [x for x, _ in DIST], [y for _, y in DIST], period=TWO))
    assert abs(got - c) < 1e-3, (a, got, c)
print(len(PAIRS), "pairs, c from", min(c for _, c in DIST), "to", max(c for _, c in DIST), "rho at the ends", rho(A1), rho(A2))
ARC = [ends((A1,), rho(A1))[0][0]] + [ends((a,), PAIRS[a][1])[0][0] for a in sorted(PAIRS)] + [ends((A2,), rho(A2))[0][0]]
B0, C0 = solve(*START)
TWOWAYS = [flow(AXES, P, dirs(np.array([x])), 160, C0 / 160)[:, 0, :3] for x in (math.pi, B0)]
AZ, EL = math.degrees(math.atan2(-P[1], -P[0])), -math.degrees(math.asin(P[2] / np.linalg.norm(P)))
ALT = ("On the left an ellipsoid with a closed curve with four tips. Inside it a thick arc joins two opposite tips, and two thin curves "
       "come from both sides and meet on the arc. On the right two waves over a full turn. The lower one touches the upper one at two places.")


@figure("g8-svar-cut-ellipsoid", size=(FULL, 2.7), panels=2, ratios=(1.1, 1.0), share=False, view=(AZ, EL), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(lambda u, v: ellipsoid(u, v, AXES), 0, math.pi, 0, TWO, 20, 40), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    eye, w = np.array(s.cam.eye), 1 / np.array(AXES) ** 2
    draw_curve(a, np.vstack([LOCUS[::4], LOCUS[:1]]), eye, w, color="ink", width=0.9)
    for way in TWOWAYS:
        draw_curve(a, way, eye, w, hidden=False, color="series2", width=1.1)
    draw_curve(a, ARC, eye, w, color="series1", width=2.4)
    a.point(TWOWAYS[0][-1], r=1.9)
    p = Plot(b, (0, TWO), (2.5, 5), xlabel=r"\alpha", W=3.0, H=2.1, xticks=[(A1, "1.72"), (A2, "4.86"), (TWO, r"2\pi")],
             yticks=[(3, "3"), (4, "4"), (5, "5")])
    for x in (A1, A2):
        p.path([(x, 2.5), (x, rho(x))], color="muted", width=0.5, dash="dashed")
    p.path(list(zip(ALPHA[::6], RHO[::6])) + [(TWO, RHO[0])], color="ink", width=0.9)
    wrap = float(np.interp(0, [x for x, _ in DIST], [y for _, y in DIST], period=TWO))
    p.path([(0, wrap)] + DIST + [(TWO, wrap)], color="series1", width=1.6)
    for x in (A1, A2):
        p.dot((x, rho(x)), r=1.8)
    p.label((math.pi, rho(math.pi)), r"\rho", pos="above", gap=3)
    p.label((math.pi, 3.50988), "c", pos="below", color="series1", gap=4)
