"""N7, Chapter 8, fig:sptr-opening. The spectra of the four operators of Chapter 3.

The right shift S on l^2 has the closed unit disc, the multiplication M on L^2[0, 1] the segment [0, 1], the Volterra
operator V the point 0, and the operator K with the kernel min(x, y) - xy the points 1/(n^2 pi^2) and their limit 0.
The program checks the last values on a discretized K: the largest eigenvalues of the matrix of the kernel at the
midpoints of 400 cells, times 1/400, agree with 1/(n^2 pi^2) for n = 1, ..., 4 to four digits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 400
NK = 12
XS = (np.arange(N) + 0.5) / N
KMAT = (np.minimum.outer(XS, XS) - np.outer(XS, XS)) / N
TOP = np.sort(np.linalg.eigvalsh(KMAT))[::-1]
KEIG = [1 / (n * n * math.pi ** 2) for n in range(1, NK + 1)]
assert all(abs(TOP[n] - KEIG[n]) < 1e-4 for n in range(4))

ALT = ("Four panels, each with the unit circle drawn thin as a guide and the axes through 0. First, for the right "
       "shift S, the closed unit disc is shaded. Second, for the multiplication M, a thick segment on the real axis "
       "from 0 to 1. Third, for the Volterra operator V, a single dot at 0. Fourth, for the operator K of the "
       "string, a dot at 0 and dots at 1/pi^2, about 0.10, and at smaller points that crowd towards 0.")


def frame(c, title):
    c.view(-1.25, 1.25, -1.25, 1.25)
    c.segment((-1.2, 0), (1.2, 0), color="muted", width=0.4)
    c.segment((0, -1.2), (0, 1.2), color="muted", width=0.4)
    c.circle((0, 0), 1, color="muted", width=0.5)
    c.caption = title


@figure("n7-sptr-opening", size=(FULL * 0.95, 1.55), panels=4, aspect="equal", alt=ALT)
def opening(s, m, v, k):
    frame(s, "$S$")
    a = np.linspace(0, 2 * np.pi, 145)
    s.region(np.stack([np.cos(a), np.sin(a)], axis=1), color="accent", k=0.7, edge="accent", width=1.2)
    frame(m, "$M$")
    m.segment((0, 0), (1, 0), color="accent", width=2.2)
    m.point((0, 0), color="accent")
    m.point((1, 0), color="accent", label="1", pos="below left", size="scriptsize", lcolor="ink", halo=True)
    frame(v, "$V$")
    v.point((0, 0), color="accent", r=2)
    frame(k, "$K$")
    for e in KEIG:
        k.point((e, 0), color="accent", r=0.8)
    k.point((0, 0), color="accent", r=0.8)
    k.label((KEIG[0], 0), r"1/\pi^2", pos="above right", size="scriptsize", gap=5)
