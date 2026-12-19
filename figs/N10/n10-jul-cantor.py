"""N10, Chapter 13, fig:jul-cantor. The Cantor set K_c for c = -1.5 + 2i, of modulus 2.5.

With r = 2.2, so that r^2 - r = 2.64 >= |c| and r < |c|, the disc D_r (muted circle) contains its preimage, the two
pieces V_0 and V_1 bounded by |f(z)| = r (thm:jul-cantor). As in the proof, V_0 = G_0(D_r) is the piece
that contains the principal square root of -c, the lower one. The four pieces bounded by |f^2(z)| = r and the
eight by |f^3(z)| = r are drawn darker, from a grid of 520 by 520 points over [-2.4, 2.4]^2 (julkit); the dots are 300
of 2000 points of K_c by inverse iteration. The inverse branches contract by at least kappa = 1/(2 sqrt(|c| - r)) =
0.9129. The program checks the numbers, that each level has 2, 4 and 8 pieces, and that the points of K_c lie in the
pieces of level 3 at the grid points.
"""

import cmath
import math

import numpy as np
from julkit import inverse_points, modulus_field, outlines, plane

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

C = complex(-1.5, 2.0)
R = 2.2
assert abs(abs(C) - 2.5) < 1e-12 and R * R - R >= abs(C) and R < abs(C)
KAPPA = 1 / (2 * math.sqrt(abs(C) - R))
assert abs(KAPPA - 0.9129) < 1e-4
B = 2.4
N = 520
Z = plane(-B, B, -B, B, N, N)
LEVELS = [outlines(modulus_field(C, Z, n), R, -B, B, -B, B) for n in (1, 2, 3)]
assert [len(lv) for lv in LEVELS] == [2, 4, 8]
PTS = inverse_points(C, 2000, seed=5)
F3 = modulus_field(C, Z, 3)
ij = np.rint((PTS.imag + B) / (2 * B) * (N - 1)).astype(int), np.rint((PTS.real + B) / (2 * B) * (N - 1)).astype(int)
assert np.mean(F3[ij] <= R) > 0.97

ROOT = cmath.sqrt(-C)
assert ROOT.real > 0 and ROOT.imag < 0
MEAN = [complex(sum(x for x, _ in s), sum(y for _, y in s)) / len(s) for s in LEVELS[0]]
NAMES = ["V_0", "V_1"] if abs(MEAN[0] - ROOT) < abs(MEAN[1] - ROOT) else ["V_1", "V_0"]
assert MEAN[NAMES.index("V_0")].imag < MEAN[NAMES.index("V_1")].imag

ALT = ("A circle; inside it two light ovals, inside each two darker pieces, inside each of those two darker still, "
       "eight in all, and in each of the eight a small cluster of dots.")


@figure("n10-jul-cantor", size=(FULL, 2.6), aspect="equal", alt=ALT)
def cantor(c):
    c.view(-B, B, -B, B)
    c.circle((0, 0), R, color="muted", width=style.CTRL)
    for lv, k in zip(LEVELS, (0.85, 0.65, 0.4)):
        for s in lv:
            c.path(s, color=None, closed=True, fill=tint("ink", k))
    for z in PTS[:300]:
        c.point((z.real, z.imag), color="accent", r=0.6)
    c.label((R * 0.72, R * 0.72), "D_r", pos="above right", size="footnotesize")
    for s, name in zip(LEVELS[0], NAMES):
        xs, ys = zip(*s)
        c.label((sum(xs) / len(xs), max(ys)), name, pos="above", size="footnotesize")
