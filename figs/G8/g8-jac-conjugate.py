"""G8, Chapter 5, fig:jac-conjugate.

The ellipsoid with the half axes 1, 1.2, 1.5 and the point p = (0.7821, 0.5127, 0.6804), which has the angles 1.1 and 0.5.
For 720 directions alpha the program solves c'' = -(Hess F(c', c')/|grad F|^2) grad F and f'' + Kf = 0 with f(0) = 0, f'(0) = 1, up to the first zero
rho(alpha) of f. The angle alpha is 0 for the tangent part of the z axis. (a) 48 of these geodesics up to c(alpha) = c(rho(alpha)), and the closed curve of the points c(alpha), seen from the
direction of -p. (b) rho(alpha).

The program checks with parabolas through the extreme values that rho goes from 2.92674 to 4.69352, as in the Go package, that rho' changes its
sign 4 times, and that c' = rho' gamma' as in @eq:jac-envelope.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rcurkit import Plot
from g8rgeokit import Quadric, frame
from mhb.figlib import FULL, figure

AXES = (1.0, 1.2, 1.5)
Q = Quadric(AXES)
P = ellipsoid(1.1, 0.5, AXES)
assert np.allclose(P, (0.7821, 0.5127, 0.6804), atol=5e-5)
E1, E2 = frame(Q, P, (0, 0, 1))
M, H = 720, 0.01
ALPHA = 2 * math.pi * np.arange(M) / M
W = 1 / np.array(AXES) ** 2


def rate(y):
    x, v, f, g = y[:, :3], y[:, 3:6], y[:, 6], y[:, 7]
    m = W * x
    mm = (m * m).sum(axis=1)
    k = W.prod() / mm ** 2
    acc = -((W * v * v).sum(axis=1) / mm)[:, None] * m
    return np.hstack([v, acc, g[:, None], (-k * f)[:, None]])


y = np.hstack([np.tile(P, (M, 1)), np.outer(np.cos(ALPHA), E1) + np.outer(np.sin(ALPHA), E2), np.zeros((M, 1)), np.ones((M, 1))])
hist = [y]
for _ in range(500):
    k1 = rate(y)
    k2 = rate(y + H / 2 * k1)
    k3 = rate(y + H / 2 * k2)
    k4 = rate(y + H * k3)
    y = y + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    hist.append(y)
hist = np.array(hist)
RHO, END, VEL, TRACK = np.zeros(M), np.zeros((M, 3)), np.zeros((M, 3)), []
for i in range(M):
    f = hist[:, i, 6]
    j = next(j for j in range(1, len(f)) if f[j] <= 0)
    s = f[j - 1] / (f[j - 1] - f[j])
    RHO[i] = (j - 1 + s) * H
    x0, v0 = hist[j - 1, i, :3], hist[j - 1, i, 3:6]
    acc = rate(hist[j - 1, i:i + 1])[0, 3:6]
    END[i], VEL[i] = x0 + s * H * v0 + (s * H) ** 2 / 2 * acc, v0 + s * H * acc
    TRACK.append(np.vstack([hist[:j:6, i, :3], END[i]]))
D = np.roll(RHO, -1) - RHO
TURN = [i for i in range(M) if D[i - 1] * D[i] < 0]
assert len(TURN) == 4


def top(i):
    a, b, c = RHO[i - 1], RHO[i], RHO[(i + 1) % M]
    return b - (c - a) ** 2 / (8 * (a - 2 * b + c))


VALUES = sorted(top(i) for i in TURN)
print("extreme values of rho:", VALUES, "at", [round(float(ALPHA[i]), 3) for i in TURN])
assert abs(VALUES[0] - 2.92674) < 2e-4 and abs(VALUES[-1] - 4.69352) < 2e-4
STEP = 2 * math.pi / M
DC, DR = (np.roll(END, -1, axis=0) - np.roll(END, 1, axis=0)) / (2 * STEP), (np.roll(RHO, -1) - np.roll(RHO, 1)) / (2 * STEP)
assert np.max(np.linalg.norm(DC - DR[:, None] * VEL, axis=1)) < 2e-3
AZ, EL = math.degrees(math.atan2(-P[1], -P[0])), -math.degrees(math.asin(P[2] / np.linalg.norm(P)))
ALT = ("On the left an ellipsoid with many thin curves that come from its back over the edge and end on a thick closed curve with four "
       "tips. On the right a wave over the angle from 0 to a full turn with two maxima and two minima.")


@figure("g8-jac-conjugate", size=(FULL, 2.7), panels=2, ratios=(1.1, 1.0), share=False, view=(AZ, EL), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(lambda u, v: ellipsoid(u, v, AXES), 0, math.pi, 0, 2 * math.pi, 20, 40), color="light", width=0.05, k=(0.35, 0.95))
    eye = np.array(s.cam.eye)
    for i in range(0, M, 15):
        s.curve([q for q in TRACK[i] if (W * q) @ eye > -0.12], color="accent", width=0.5, bias=0.3)
    s.curve(np.vstack([END[::4], END[:1]]), color="ink", width=1.8, bias=0.5)
    s.draw()
    p = Plot(b, (0, 2 * math.pi), (2.5, 5), xlabel=r"\alpha", ylabel=r"\rho", W=3.0, H=2.1,
             xticks=[(math.pi, r"\pi"), (2 * math.pi, r"2\pi")], yticks=[(3, "3"), (4, "4"), (5, "5")])
    p.path(list(zip(ALPHA[::6], RHO[::6])) + [(2 * math.pi, RHO[0])], color="accent", width=1.3)
    for i in TURN:
        p.dot((ALPHA[i], RHO[i]), r=1.6)
