"""G9, Chapter 9, fig:hcob-trade. A 1-handle is traded for a 3-handle. A schematic picture in space.

V is a part of the plane z = 0. The 1-handle h is a tube around the half circle x = -cos s, z = sin s, 0 <= s <= pi. The circle C runs over the
tube and comes back in V. The 2-handle k is a dome over the small circle C0, and k' fills the space under it. In (c) k is the disc in C.
The program checks that C0 lies in V away from the feet of h and that C closes up.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

CAM = Camera(-76, 34)
R = 0.2
S = np.linspace(0, math.pi, 41)
T = np.linspace(0, 2 * math.pi, 61)
ARCH = np.stack([-np.cos(S), 0 * S, np.sin(S)], axis=1)
OVER = np.stack([-(1 + 0 * S) * np.cos(S), 0 * S - R, np.sin(S)], axis=1)
BACK_ = np.stack([np.cos(S), -R - 0.45 * np.sin(S), 0 * S], axis=1)
LOOP = np.concatenate([OVER, BACK_[1:]])
assert np.allclose(LOOP[0], LOOP[-1]) and np.allclose(OVER[-1], BACK_[0])
C0, R0 = np.array([2.0, -0.55, 0]), 0.5
SMALL = C0 + R0 * np.stack([np.cos(T), np.sin(T), 0 * T], axis=1)
assert min(np.hypot(*(SMALL - np.array([1.0, 0, 0]))[:, :2].T)) > R + 0.1

ALT = ("Three panels with a flat sheet V and a bent tube h on it. In the first a circle C runs along the tube and back in the "
       "sheet. In the second there is also a small circle with a dome over it. In the third the space inside the "
       "circle C is filled, and beside this disc there is a thin body.")


def tube(ax):
    """The outline of the tube: the two curves at the distance R from the middle arch in the picture, and the two feet."""
    m = CAM.project(ARCH)
    d = np.gradient(m, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    n = np.stack([-d[:, 1], d[:, 0]], axis=1)
    ax.path(np.concatenate([m + R * n, (m - R * n)[::-1]]), color=None, closed=True, fill=tint("series1", 0.72))
    for sign in (1, -1):
        ax.path(m + sign * R * n, color="series1", width=1.0)
    for c in (-1, 1):
        foot = np.stack([c + R * np.cos(T), R * np.sin(T), 0 * T], axis=1)
        ax.path(foot, color="series1", width=0.8, closed=True, fill=tint("series1", 0.72))


def draw(ax, step):
    ax.camera = CAM
    ax.path([(-1.75, -2.25, 0), (2.75, -2.25, 0), (2.75, 0.75, 0), (-1.75, 0.75, 0)], color="muted", width=0.8, closed=True,
            fill=tint("muted", 0.88))
    if step == 2:
        far = np.stack([np.cos(S), -R - 1.3 * np.sin(S), 0 * S], axis=1)
        tube(ax)
        ax.path(LOOP, color=None, closed=True, fill=tint("series2", 0.66), opacity=0.92)
        ax.path(np.concatenate([BACK_, far[::-1]]), color="ink", width=0.7, dash="dashed", closed=True, fill=tint("ink", 0.72))
    else:
        tube(ax)
    if step == 1:
        up = np.stack([C0[0] + R0 * np.cos(S), C0[1] + 0 * S, 1.0 * np.sin(S)], axis=1)
        front = C0 + R0 * np.stack([-np.cos(S), -np.sin(S), 0 * S], axis=1)
        ax.path(np.concatenate([up, front[1:-1]]), color=None, closed=True, fill=tint("ink", 0.72))
        ax.path(up, color="series2", width=2.2)
        ax.path(SMALL, color="ink", width=1.2, closed=True)
        ax.label((C0[0], C0[1], 1.0), "k", pos="above", color="series2", gap=4)
        ax.label((C0[0], C0[1], 0.62), "k'", pos="center")
        ax.label((C0[0], C0[1] - R0, 0), "C_0", pos="below", gap=3)
    ax.path(LOOP, color="series2" if step == 2 else "ink", width=1.6, closed=True)
    if step == 0:
        ax.label((0, -R - 0.45, 0), "C", pos="below", gap=3)
    if step == 2:
        ax.label((0, -R, 0.42), "k", pos="center")
        ax.label((0, -R - 0.87, 0), "k'", pos="center")
    ax.label((-0.72, 0, 0.9), "h", pos="above left", color="series1", gap=5)
    ax.label((-1.4, -1.8, 0), "V", pos="center")


@figure("g9-hcob-trade", size=(FULL, 1.7), panels=3, share=True, alt=ALT)
def trade(a, b, c):
    for step, ax in enumerate((a, b, c)):
        draw(ax, step)
