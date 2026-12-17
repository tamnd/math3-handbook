"""G4, Chapter 4, fig:pou-opening.

Two panels. (a) The unit circle with the three open arcs U_k of half-width w = 1.4 about the angles
c_k = 2 pi (k - 1)/3, drawn at the radii 1.14, 1.26 and 1.38 so that their overlaps show. (b) The partition of unity
psi_k = beta_k / (beta_1 + beta_2 + beta_3) of alg:pou-partition, with beta_k = h((R^2 - d^2)/(R^2 - r^2)), r = 1.1,
R = 1.3 and d the angle to c_k, drawn over theta in [0, 2 pi] as three stacked bands: the band of psi_k lies between
psi_1 + ... + psi_{k-1} and psi_1 + ... + psi_k, and the top curve is the constant 1.

The program checks that the sum is 1 on a fine grid, that each psi_k is 0 at the angles at least R from c_k, so that
its support lies in U_k, and that the three closed arcs d <= r cover the circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = [2 * math.pi * k / 3 for k in range(3)]
r, R, W = 1.1, 1.3, 1.4
COLORS = ["series1", "series2", "series3"]
Y = 2.6  # the height of 1 in panel (b)


def flat(t):
    return math.exp(-1 / t) if t > 0 else 0.0


def step(t):
    return flat(t) / (flat(t) + flat(1 - t))


def dist(s, t):
    d = abs(s - t) % (2 * math.pi)
    return min(d, 2 * math.pi - d)


def psi(t):
    b = [step((R * R - dist(t, c) ** 2) / (R * R - r * r)) for c in C]
    return [x / sum(b) for x in b]


TS = np.linspace(0, 2 * math.pi, 721)
PS = np.array([psi(t) for t in TS])
assert np.allclose(PS.sum(axis=1), 1, atol=1e-14)
for k, c in enumerate(C):
    assert all(PS[i, k] == 0 for i, t in enumerate(TS) if dist(t, c) >= R)
assert all(min(dist(t, c) for c in C) <= r for t in TS) and R < W

ALT = ("Two panels. On the left, a circle with three overlapping open arcs drawn just outside it at three radii, "
       "each of angular half-width 1.4, centred at the angles 0, 120 and 240 degrees. On the right, three coloured "
       "bands stacked over the angle from 0 to 2 pi, whose top edge is the constant 1; each band rises from 0 to "
       "its full height and back to 0 inside the matching arc.")


@figure("g4-pou-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def opening(a, b):
    a.circle((0, 0), 1, color="ink", width=0.8)
    for k, c in enumerate(C):
        rad = 1.14 + 0.12 * k
        ts = np.linspace(c - W, c + W, 120)
        a.path([(rad * math.cos(t), rad * math.sin(t)) for t in ts], color=COLORS[k], width=1.6)
        a.label((rad * math.cos(c), rad * math.sin(c)), f"U_{k + 1}", color=COLORS[k],
                pos=["right", "above left", "below left"][k])
    a.view(-1.75, 1.75, -1.65, 1.65)
    b.axes(0, 2 * math.pi, 0, 1.1 * Y, xlabel=r"\theta", ylabel="", xticks=(0, math.pi, 2 * math.pi),
           xticklabels=("0", r"\pi", r"2\pi"), yticks=(Y,), yticklabels=("1",))
    low = np.zeros(len(TS))
    for k in range(3):
        high = low + Y * PS[:, k]
        pts = list(zip(TS, high)) + list(zip(TS[::-1], low[::-1]))
        b.region(pts, color=COLORS[k], k=0.55, edge=COLORS[k], width=0.6)
        low = high
    for k, x in enumerate((0.25, 2.1, 4.2)):
        b.label((x, 0.5 * Y), rf"\psi_{k + 1}", color="ink")
    b.label((6.0, 0.5 * Y), r"\psi_1", color="ink")
