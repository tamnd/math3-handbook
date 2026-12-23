"""G9, Chapter 4, fig:oint-crossings. The signs of crossings, and a diagram of the Whitehead link.

The sign of a crossing is the sign of the z-component of (over x under), the cross product of the two directions in the plane.
(c) L is a curve with one crossing with itself, and K is a circle. The diagram alternates: along each curve the crossings are
over, under, over, and so on. The program finds the four crossings of K with L, gives them the heights of the alternating
diagram and checks that the signs are +, +, -, - and that both halves have the sum 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
N = 720
T = TAU * np.arange(N) / N
L = np.stack([1.5 * np.sin(T), 0.72 * np.sin(2 * T)], axis=1)       # from the centre up to the right, back, up to the left
R = 0.98
K = np.stack([R * np.cos(T), R * np.sin(T)], axis=1)


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


HITS = []
for i in range(N):
    p, q = L[i], L[(i + 1) % N]
    if (p @ p < R * R) != (q @ q < R * R):
        s = (R - np.linalg.norm(p)) / (np.linalg.norm(q) - np.linalg.norm(p))
        x = p + s * (q - p)
        k = int(round(math.atan2(x[1], x[0]) % TAU / TAU * N)) % N
        HITS.append((i, k, x, q - p, np.array([-x[1], x[0]])))
assert len(HITS) == 4
# along L: centre over, P1 under, P2 over, centre under, P3 over, P4 under
L_OVER = [False, True, True, False]
SIGNS = [int(np.sign(cross(dl, dk) if over else cross(dk, dl))) for (_, _, _, dl, dk), over in zip(HITS, L_OVER)]
assert sorted(SIGNS) == [-1, -1, 1, 1]
assert sum(s for s, o in zip(SIGNS, L_OVER) if o) == 0 and sum(s for s, o in zip(SIGNS, L_OVER) if not o) == 0
AROUND = [o for _, o in sorted(zip([h[1] for h in HITS], L_OVER))]
assert all(AROUND[i] != AROUND[i - 1] for i in range(4))             # K alternates too

ALT = ("Three panels. The first two show a crossing of two arrows, where the lower one is broken. In the first, the upper arrow "
       "goes up to the right and the lower one up to the left, with the sign plus 1. In the second they are exchanged, with the "
       "sign minus 1. The third shows a circle K and a curve L in the form of an eight, with four signed crossings between "
       "them: two are plus and two are minus.")


@figure("g9-oint-crossings", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def crossings(a, b, c):
    for ax, over in ((a, np.array([1.0, 1.0])), (b, np.array([-1.0, 1.0]))):
        under = np.array([-over[0], over[1]])
        sign = int(np.sign(cross(over, under)))
        assert sign == (1 if ax is a else -1)
        ax.view(-1.4, 1.4, -1.6, 1.1)
        ax.segment(tuple(-0.85 * under), tuple(-0.16 * under), color="series2", width=1.5)
        ax.arrow(tuple(0.16 * under), tuple(0.85 * under), color="series2", width=1.5)
        ax.arrow(tuple(-0.85 * over), tuple(0.85 * over), color="series1", width=1.5)
        ax.label((0, -1.3), "+1" if sign > 0 else "-1", pos="center")

    c.view(-1.95, 1.95, -1.35, 1.35)
    gap = 15
    L_CUTS = sorted([h[0] for h, o in zip(HITS, L_OVER) if not o] + [N // 2])      # L goes under itself at the centre
    K_CUTS = sorted(h[1] for h, o in zip(HITS, L_OVER) if o)
    for curve, cuts, color, g in ((L, L_CUTS, "series2", 10), (K, K_CUTS, "series1", gap)):
        for u, w in zip(cuts, cuts[1:] + [cuts[0] + N]):
            c.path([curve[i % N] for i in range(u + g, w - g + 1, 3)], color=color, width=1.5)
    for curve, i, color in ((L, N // 4 + 6, "series2"), (K, N // 4 + 14, "series1")):
        c.path([curve[i - 8], curve[i - 4], curve[i]], color=color, width=1.5, arrow="->")
    for (_, _, x, _, _), s in zip(HITS, SIGNS):
        c.label(x, "+1" if s > 0 else "-1", pos=("above " if x[1] > 0 else "below ") + ("right" if x[0] > 0 else "left"), gap=7)
    c.label(K[3 * N // 4], "K", pos="below", color="series1", gap=5)
    c.label((1.5, 0), "L", pos="right", color="series2", gap=5)
