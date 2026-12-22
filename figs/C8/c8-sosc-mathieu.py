"""C8, Chapter 4, fig:sosc-mathieu. The stability chart of x'' + (a + b cos t) x = 0.

The trace of the monodromy matrix on a grid of [-0.5, 2.7] x [0, 1] with 101 rows, by the Runge-Kutta method with 400 steps.
The columns are 0.008 apart, and closer near the narrow tongues at a = 1 and a = 9/4. In each row the ends of the intervals
with |tr| > 2 are found by linear interpolation, and the intervals of neighboring rows are joined into regions. The program asserts tr = 2 cos(2 pi sqrt a) for b = 0, the trace -2.02467 at
(1/4, 0.05) and 1.901 for the inverted pendulum with the rate 20 at (-1/400, 0.1), and that the regions start at a = 0,
1/4, 1 and 9/4.
"""

import math

import numpy as np
from sosckit import trace

from mhb.figlib import figure, style

NB = 101
AS = np.unique(np.concatenate([np.linspace(-0.5, 2.7, 401), np.linspace(0.9, 1.2, 601), np.linspace(2.24, 2.36, 601)]))
NA = len(AS)
BS = np.linspace(0, 1.0, NB)


def tr(a, b, n=400):
    a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float))
    return trace(lambda t: a + b * math.cos(t), n=n)


AA, BB = np.meshgrid(AS, BS)
D = tr(AA, BB)
pos = AS > 0
assert np.max(np.abs(D[0, pos] - 2 * np.cos(2 * math.pi * np.sqrt(AS[pos])))) < 1e-6
assert abs(tr(0.25, 0.05, 2000) + 2.02467) < 5e-6 and abs(tr(-0.0025, 0.1, 2000) - 1.901) < 5e-4
G = np.abs(D) - 2


def runs(g):
    out, lo = [], None
    for i in range(NA):
        if g[i] > 0 and lo is None:
            lo = AS[0] if i == 0 else AS[i - 1] + (AS[i] - AS[i - 1]) * (-g[i - 1]) / (g[i] - g[i - 1])
        if lo is not None and (i == NA - 1 or g[i + 1] <= 0):
            hi = AS[-1] if i == NA - 1 else AS[i] + (AS[i + 1] - AS[i]) * g[i] / (g[i] - g[i + 1])
            out.append((float(lo), float(hi)))
            lo = None
    return out


BASES = (0.0, 0.25, 1.0, 2.25)
REG = [[(0.0, -0.5, 0.0)]] + [[(0.0, x, x)] for x in BASES[1:]]
for j in range(1, NB):
    for lo, hi in runs(G[j]):
        k = min(range(4), key=lambda i: abs(0.5 * (lo + hi) - 0.5 * (REG[i][-1][1] + REG[i][-1][2])))
        assert REG[k][-1][0] < BS[j]
        REG[k].append((float(BS[j]), lo, hi))
assert all(r[-1][0] == BS[-1] for r in REG)
assert all(abs(0.5 * (r[1][1] + r[1][2]) - x) < 0.05 for r, x in zip(REG[1:], BASES[1:]))
assert REG[0][-1][2] < 0 and REG[0][50][2] < -0.05

ALT = ("The plane with a from minus 0.5 to 2.7 across and b from 0 to 1 up. Shaded regions rise from the points one fourth, 1 "
       "and nine fourths of the bottom axis and widen upward, the first one most. Another shaded region covers the left "
       "part, and its edge starts at 0 and bends to the left, so a thin white strip lies over negative a.")


@figure("c8-sosc-mathieu", size=(4.6, 2.8), aspect="auto", alt=ALT)
def chart(c):
    c.view(-0.62, 2.95, -0.15, 1.2)
    for r in REG:
        c.region([(hi, b) for b, lo, hi in r] + [(lo, b) for b, lo, hi in r][::-1], color="accent")
        c.path([(hi, b) for b, lo, hi in r if hi < 2.7 - 1e-9], color="accent", width=style.VECTOR)
        if r is not REG[0]:
            c.path([(lo, b) for b, lo, hi in r], color="accent", width=style.VECTOR)
    c.axes(-0.5, 2.78, 0, 1.08, xlabel="a", ylabel="b", xticks=(0.25, 1, 2.25),
           xticklabels=(r"\frac14", "1", r"\frac94"), yticks=(0.5, 1), zero="", over=0.0, halo=("y0.5", "y1"))
    c.label((0, 0), "0", pos="below", gap=3, size="footnotesize")
    for x in BASES[1:]:
        c.point((x, 0), r=2.2)
