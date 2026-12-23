"""G9, Chapter 4, fig:oint-linking. A disc bounded by a circle K and a closed curve L that goes through it.

K is the unit circle of the plane z = 0, directed counterclockwise, and D is its disc with the orientation (e1, e2). A crossing of
L with D has the sign of the z-component of the direction of L. (a) L goes through D once, upwards. (b) L goes through D once
up and once down. The program finds the crossings, and it checks the linking numbers 1 and 0 with the integral of Gauss.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU = 2 * math.pi
CAM = Camera(-68, 24)
N = 600
T = TAU * np.arange(N) / N
K = np.stack([np.cos(T), np.sin(T), 0 * T], axis=1)
L1 = np.stack([0.95 - 0.85 * np.cos(T) + 0.05, 0.12 * np.sin(2 * T), 0.95 * np.sin(T)], axis=1)
L2 = np.stack([0.55 * np.cos(T), 0.2 * np.sin(T), 0.35 + 0.75 * np.sin(T) + 0.15 * np.cos(2 * T)], axis=1)


def through(c):
    out = []
    for p, q in zip(c, np.roll(c, -1, axis=0)):
        if (p[2] < 0) != (q[2] < 0):
            x = p + p[2] / (p[2] - q[2]) * (q - p)
            if x[0] ** 2 + x[1] ** 2 < 1:
                out.append((x, 1 if q[2] > p[2] else -1))
    return out


def gauss(k, c):
    """(1 / 4 pi) times the double integral of det(x - y, dx, dy) / |x - y|^3, by the trapezoidal rule."""
    dk = (np.roll(k, -1, axis=0) - np.roll(k, 1, axis=0)) / 2
    dc = (np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0)) / 2
    d = k[:, None, :] - c[None, :, :]
    num = np.einsum("ijk,ijk->ij", d, np.cross(dk[:, None, :], dc[None, :, :]))
    return (num / np.linalg.norm(d, axis=2) ** 3).sum() / (4 * math.pi)


H1, H2 = through(L1), through(L2)
assert [s for _, s in H1] == [1] and sorted(s for _, s in H2) == [-1, 1]
assert np.allclose(gauss(K, L1), 1, atol=1e-3) and np.allclose(gauss(K, L2), 0, atol=1e-3)


def hidden(p):
    """The disc lies between the point and the eye."""
    s = -p[2] / CAM.eye[2]
    if s <= 0:
        return False
    q = p + s * CAM.eye
    return q[0] ** 2 + q[1] ** 2 < 1


def over_rim(c, idx):
    """The parts of a visible run of c that pass in front of K, for the white gap in K."""
    out, last = [], None
    for n, i in enumerate(idx):
        s = -c[i][2] / CAM.eye[2]
        q = c[i] + s * CAM.eye
        if s < 0 and 0.72 < q[0] ** 2 + q[1] ** 2 < 1.4:
            if last != n - 1:
                out.append([])
            out[-1].append(i)
            last = n
    return [part for part in out if len(part) > 1]


def inside(c, part):
    """The points of a part that the eye sees on the disc: there the gap gets the colour of the disc."""
    return [i for i in part if (c[i][:2] - c[i][2] / CAM.eye[2] * CAM.eye[:2]) @ (c[i][:2] - c[i][2] / CAM.eye[2] * CAM.eye[:2]) < 0.98]


def runs(c):
    flags = [hidden(p) for p in c]
    start = next(i for i in range(len(c)) if flags[i] != flags[i - 1])
    order = [(start + i) % len(c) for i in range(len(c))]
    out, part = [], [order[0]]
    for i in order[1:]:
        if flags[i] != flags[part[-1]]:
            out.append((flags[part[0]], part + [i]))
            part = [i]
        else:
            part.append(i)
    return out + [(flags[part[0]], part + [order[0]])]


ALT = ("Two panels with a shaded disc in space whose boundary circle K is directed counterclockwise. On the left, a ring L goes "
       "through the disc once, upwards, at a point with the sign plus 1. On the right, a ring L goes through the disc twice, at "
       "a point with the sign plus 1 and a point with the sign minus 1.")


def draw(ax, c, hits, tips, names):
    ax.camera = CAM
    parts = runs(c)
    for h, idx in parts:
        if h:
            ax.path(c[idx[::4] + [idx[-1]]], color="series2", width=0.9, dash="dashed")
    ax.path(K[::5], color="series1", width=1.4, closed=True, fill="series1", opacity=0.22)
    ax.path(K[::5], color="series1", width=1.4, closed=True)
    for i in (N * 70 // 100,):
        ax.path(K[i - 12:i + 1:4], color="series1", width=1.4, arrow="->")
    for h, idx in parts:
        if not h:
            for part in over_rim(c, idx):
                ax.path(c[part], color="white", width=4.2)
                if len(inside(c, part)) > 1:
                    ax.path(c[inside(c, part)], color=tint("series1", 0.78), width=4.4)
            ax.path(c[idx[::4] + [idx[-1]]], color="series2", width=1.4)
    for i in tips:
        ax.path(c[i - 12:i + 1:4], color="series2", width=1.4, arrow="->")
    for (x, s), pos in zip(hits, names):
        ax.point(x, color="ink", r=2.0)
        ax.label(x, "+1" if s > 0 else "-1", pos=pos, gap=4)


@figure("g9-oint-linking", size=(FULL * 0.92, 2.2), panels=2, share=False, alt=ALT)
def linking(a, b):
    draw(a, L1, H1, (N // 5,), ["left"])
    a.label(K[N * 48 // 100], "K", pos="left", color="series1", gap=5)
    a.label(L1[N // 2], "L", pos="right", color="series2", gap=5)
    draw(b, L2, H2, (N // 8,), ["right" if x[0] < 0 else "left" for x, _ in H2])
    b.label(K[N * 48 // 100], "K", pos="left", color="series1", gap=5)
    b.label(L2[N // 9], "L", pos="right", color="series2", gap=5)
