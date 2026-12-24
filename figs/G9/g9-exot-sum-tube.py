"""G9, Chapter 10, fig:exot-sum-tube. The sum of an h-cobordism and a sphere along an arc.

The spheres are drawn as circles and the cobordisms as cylinders over them. The large circle has the radius R and the center 0. The small one
has the radius Q and the center D (cos B, sin B). The program checks that the two circles meet in the ends of the arc that is cut out.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R, Q, D, B = 0.72, 0.5, 0.97, math.radians(57)
V = np.array([1.6, 0.85])                                       # the direction of t in the picture
W = math.atan2(V[1], V[0])
N = D * np.array([math.cos(B), math.sin(B)])
CUT = math.acos((D * D + R * R - Q * Q) / (2 * D * R))          # half of the arc that is cut from the large circle
OPEN = math.acos((D * D + Q * Q - R * R) / (2 * D * Q))         # half of the arc that is cut from the small circle


def big(t):
    return R * np.stack([np.cos(t), np.sin(t)], axis=-1)


def small(t):
    return N + Q * np.stack([np.cos(t), np.sin(t)], axis=-1)


for s in (-1, 1):
    assert np.allclose(big(B + s * CUT), small(B + math.pi - s * OPEN))

ALT = ("Three panels. First a long cylinder with a line along its upper side and a colored strip around the line. Then a thinner cylinder "
       "whose front circle has a gap below. Then the first cylinder with the thinner one in the place of the strip. Its front is one closed "
       "curve from two arcs.")


def sweep(ax, curve, colour, k=0.8):
    """The visible side of the cylinder over a full circle, and its two outer lines."""
    back = curve(np.linspace(W - math.pi / 2, W + math.pi / 2, 61)) + V
    front = curve(np.linspace(W + math.pi / 2, W + 3 * math.pi / 2, 61))
    ax.path(np.concatenate([back, front]), color=None, closed=True, fill=tint(colour, k))
    for s in (-1, 1):
        p = curve(np.array(W + s * math.pi / 2))
        ax.segment(p, p + V, width=1.0)
    ax.path(back, width=1.0)


def face(ax, pts):
    ax.path(pts, width=1.3, closed=True, fill=tint("muted", 0.95))


@figure("g9-exot-sum-tube", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def tube(a, b, c):
    for ax in (a, b, c):
        ax.view(-1.05, 2.9, -1.3, 2.35)
    full = np.linspace(0, 2 * math.pi, 121)
    sweep(a, big, "series1")
    arc = big(np.linspace(B - CUT, B + CUT, 31))
    a.path(np.concatenate([arc, arc[::-1] + V]), color=None, closed=True, fill=tint("series3", 0.55))
    for p in (arc[0], arc[-1]):
        a.segment(p, p + V, color="series3", width=0.8)
    m = big(np.array(B))
    a.path([m, m + V], color="series3", width=1.5)
    a.path(big(np.linspace(W - math.pi / 2, W + math.pi / 2, 61)) + V, width=1.0)
    face(a, big(full))
    a.label(m + 0.97 * V, "c", pos="above right", color="series3", gap=4)
    a.label(arc[-1] + 0.45 * V, "A", pos="above", color="series3", gap=5)
    a.label((-0.3, -R), r"\Sigma_0", pos="below", gap=5)
    a.label(V + (0.35, -R + 0.05), r"\Sigma_1", pos="below right", gap=3)
    a.label(0.5 * V + (0.3, -0.42), "W", pos="center", color="series1")

    gap = np.linspace(B + math.pi + OPEN, B + 3 * math.pi - OPEN, 101)
    sweep(b, small, "series2")
    b.path(small(full), color=None, closed=True, fill=tint("muted", 0.95))
    b.path(small(gap), width=1.3)
    b.label(N + (-0.1, Q), r"\Sigma'", pos="above left", gap=5)
    b.label(N + 0.5 * V + (0.42, 0.05), r"\times [0, 1]", pos="center", color="series2", size="footnotesize")

    sweep(c, big, "series1")
    sweep(c, small, "series2")
    neck = big(np.array(B - CUT))
    c.segment(neck, neck + V, width=1.0)
    rest = big(np.linspace(B + CUT, B + 2 * math.pi - CUT, 101))
    face(c, np.concatenate([rest, small(gap)]))
    c.label((-0.1, -R), r"\Sigma_0 \# \Sigma'", pos="below", gap=5)
    c.label(V + (0.2, -R + 0.05), r"\Sigma_1 \# \Sigma'", pos="below right", gap=3)
    c.label(0.5 * V + (0.3, -0.42), "V", pos="center", color="series1")
