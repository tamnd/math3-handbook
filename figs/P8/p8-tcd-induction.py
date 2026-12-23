"""P8, Chapter 4, fig:tcd-induction. The sets of the induction: a set A in a product, a section and a projection.

The first factor S' is drawn as an interval, the last factor as the vertical axis. A is a bent region between two
curves. The program computes the section at the height of the point (x, omega) and the projection from the boundary, and
checks that the section is inside the projection.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

# The boundary of A in polar form around a center: a smooth closed curve.
T = np.linspace(0, 2 * math.pi, 1441)
RAD = 1 + 0.18 * np.cos(2 * T + 0.6) + 0.12 * np.sin(3 * T)
EDGE = np.stack([5.4 + 2.5 * RAD * np.cos(T), 1.75 + 1.05 * RAD * np.sin(T)], axis=1)
OMEGA = 2.55
X = 1.0


def crossings(h):
    y = EDGE[:, 1] - h
    out = []
    for i in range(len(y) - 1):
        if (y[i] < 0) != (y[i + 1] < 0):
            s = y[i] / (y[i] - y[i + 1])
            out.append(EDGE[i, 0] + s * (EDGE[i + 1, 0] - EDGE[i, 0]))
    return sorted(out)


SEC = crossings(OMEGA)
assert len(SEC) == 2
PRO = (EDGE[:, 0].min(), EDGE[:, 0].max())
assert X < PRO[0] < SEC[0] < SEC[1] < PRO[1]
LOW = EDGE[EDGE[:, 0].argmin()]
assert LOW[1] < OMEGA - 0.3

ALT = ("A bent shaded region A in a rectangle with the horizontal axis S' and the vertical axis for the last coordinate. "
       "A thin horizontal line marks the height omega. The point (x, omega) on it is on the left of A. An arrow on this "
       "line goes from the point to a thick segment, the section of A. A second arrow goes down to the right to the leftmost point of A. On the horizontal axis a "
       "thick segment marks the projection B, which is longer than the section. Two dashed "
       "lines join its ends to A.")


@figure("p8-tcd-induction", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def induction(a):
    a.axes(0, 9, 0, 3.3, xlabel="S'", ylabel="S_{n+1}", xticks=[X], xticklabels=["x"], yticks=[OMEGA],
           yticklabels=[r"\omega"], origin=(0, 0), over=0.04)
    a.region([tuple(p) for p in EDGE[::8]], color="accent")
    a.segment((0, OMEGA), (9, OMEGA), color="muted", width=0.5)
    for x in PRO:
        a.segment((x, 0), (x, EDGE[np.abs(EDGE[:, 0] - x).argmin(), 1]), color="muted", width=0.5, dash="dashed")
    a.segment((PRO[0], 0), (PRO[1], 0), color="accent", width=2.2)
    a.segment((SEC[0], OMEGA), (SEC[1], OMEGA), color="accent", width=2.2)
    a.arrow((X, OMEGA), (SEC[0] - 0.05, OMEGA), color="ink", width=1.0)
    a.arrow((X, OMEGA), tuple(LOW + np.array([-0.05, 0.04])), color="ink", width=1.0)
    a.point((X, OMEGA), r=1.6)
    a.label((X, OMEGA), r"(x, \omega)", pos="above")
    a.label(((SEC[0] + SEC[1]) / 2, OMEGA), r"A_\omega", pos="above")
    a.label((5.6, 1.4), "A", pos="center")
    a.label((PRO[1] - 0.6, 0), "B", pos="above")
