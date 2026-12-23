"""G9, Chapter 8, fig:cobd-twist. Two frames of the unit circle U in space, by the first vector v1 and the curve U+ of its ends.

(a) v1 = e3 at each point. (b) v1 turns once around U: at the angle t it is cos t e3 + sin t x, with x the outward vector. The program
finds the linking numbers of U and U+ with the integral of Gauss, 0 and 1, and that the number of signed points of U+ in the disc of U
is the same. In the drawing a curve has a gap where it passes behind the other one.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TAU = 2 * math.pi
CAM = Camera(-90, 30)
N = 720
T = TAU * np.arange(N) / N
OUT = np.stack([np.cos(T), np.sin(T), 0 * T], axis=1)
E3 = np.array([0.0, 0.0, 1.0])
LEN = 0.30
U = OUT
PHASE = 0.9
VA = np.tile(E3, (N, 1))
VB = np.cos(T + PHASE)[:, None] * E3 + np.sin(T + PHASE)[:, None] * OUT
PA, PB = U + LEN * VA, U + LEN * VB


def gauss(k, c):
    dk = (np.roll(k, -1, axis=0) - np.roll(k, 1, axis=0)) / 2
    dc = (np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0)) / 2
    d = k[:, None, :] - c[None, :, :]
    num = np.einsum("ijk,ijk->ij", d, np.cross(dk[:, None, :], dc[None, :, :]))
    return (num / np.linalg.norm(d, axis=2) ** 3).sum() / (4 * math.pi)


def through(c):
    out = 0
    for p, q in zip(c, np.roll(c, -1, axis=0)):
        if (p[2] < 0) != (q[2] < 0):
            x = p + p[2] / (p[2] - q[2]) * (q - p)
            if x[0] ** 2 + x[1] ** 2 < 1:
                out += 1 if q[2] > p[2] else -1
    return out


assert np.allclose(gauss(U, PA), 0, atol=1e-3) and np.allclose(gauss(U, PB), 1, atol=1e-3)
assert (through(PA), through(PB)) == (0, 1)
for v in (VA, VB):                         # a normal vector of length 1 at each point
    assert np.allclose(np.linalg.norm(v, axis=1), 1)
    assert np.allclose(np.einsum("ij,ij->i", v, np.stack([-np.sin(T), np.cos(T), 0 * T], axis=1)), 0)


def gaps(c, other, width=0.055):
    """Which points of c are drawn: not those that pass closely behind a point of the other curve."""
    p, q = CAM.project(c), CAM.project(other)
    keep = np.ones(len(c), bool)
    for i in range(len(c)):
        d = np.hypot(*(q - p[i]).T)
        j = int(np.argmin(d))
        keep[i] = d[j] > width or CAM.depth(c[i]) > CAM.depth(other[j])
    return keep


def draw(ax, c, keep, color):
    if keep.all():
        ax.path(c[::6], color=color, width=1.4, closed=True)
        return
    start = next(i for i in range(N) if keep[i] and not keep[i - 1])
    run = []
    for j in range(N + 1):
        i = (start + j) % N
        if keep[i] and j < N:
            run.append(i)
        elif run:
            if len(run) > 3:
                ax.path(c[run[::5] + [run[-1]]], color=color, width=1.4)
            run = []


ALT = ("Two panels, each with a circle U in space, short arrows v1 from its points and the curve U plus of their ends. On the left, all arrows go "
       "up and U plus is a second circle above U. On the right, the arrows turn once while the point goes around, and U plus winds once "
       "around U.")


@figure("g9-cobd-twist", size=(FULL, 1.75), panels=2, alt=ALT)
def twist(a, b):
    for ax, c in ((a, PA), (b, PB)):
        ax.camera = CAM
        for i in range(0, N, N // 24):
            if np.hypot(*(CAM.project(c[i]) - CAM.project(U[i]))) > 0.09:        # an arrow along the line of sight is only a tip
                ax.arrow(U[i], c[i], color="muted", width=0.7)
        draw(ax, U, gaps(U, c), "series1")
        draw(ax, c, gaps(c, U), "series2")
    a.label(U[N * 75 // 100], "U", pos="below", color="series1", gap=4)
    a.label(PA[N * 25 // 100], "U^+", pos="above", color="series2", gap=4)
    b.label(U[N * 75 // 100], "U", pos="below", color="series1", gap=4)
    k = max(range(N), key=lambda i: CAM.project(PB[i])[0])
    b.label(PB[k], "U^+", pos="right", color="series2", gap=4)
    a.label((PA[0] + U[0]) / 2, "v_1", pos="right", gap=5)
