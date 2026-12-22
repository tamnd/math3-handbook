from math import sqrt

import numpy as np
from _anpt import moebius
from mhb.figlib import FULL, figure

N = 10 ** 6
M = np.cumsum(moebius(N))
assert M[N] == 212 and M[10] == -1 and M[100] == 1
assert np.abs(M).max() == 368
x = np.arange(2, N + 1)
assert (M[2:] ** 2 < x).all()                     # |M(x)| < sqrt(x) for 1 < x <= 10^6
STEP = 2000
PTS = [(0, 0)]
for a in range(0, N, STEP):                       # the lowest and the highest value of each block, in their order
    b = M[a + 1:a + STEP + 1]
    PTS += sorted({(a + 1 + int(b.argmin()), int(b.min())), (a + 1 + int(b.argmax()), int(b.max()))})
PTS.append((N, 212))
ALT = ("The sum M of x for x up to one million, a rough curve that crosses zero many times and stays between -368 and 368. "
       "Two dashed curves, the square root of x and its negative, open like a parabola to 1000 and -1000 and contain it.")


@figure("t3-anpt-mobius", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def mertens(c):
    c.axes(0, 10, -10, 10, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[-10, -5, 0, 5, 10], over=0.3, zero="", origin=(0, -10),
           xticklabels=[r"2 \cdot 10^5", r"4 \cdot 10^5", r"6 \cdot 10^5", r"8 \cdot 10^5", "10^6"],
           yticklabels=["-1000", "-500", "0", "500", "1000"])
    c.segment((0, 0), (10, 0), color="muted", width=0.6)
    root = [(k * k / 1000, k / 10) for k in range(101)]
    c.curve(root, color="ink", dash="dashed", width=0.8)
    c.curve([(a, -b) for a, b in root], color="ink", dash="dashed", width=0.8)
    c.curve([(a / 1e5, b / 100) for a, b in PTS], width=0.5)
    c.label((5, sqrt(50)), r"\sqrt x", pos="above left", size="footnotesize")
    c.label((5, -sqrt(50)), r"-\sqrt x", pos="below left", size="footnotesize")
