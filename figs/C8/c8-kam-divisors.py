"""C8, Chapter 11, fig:kam-divisors. The least |z1 + z2 a| for 0 < max(|z1|, |z2|) <= m, on logarithmic scales.

(a) a = (sqrt 5 - 1)/2: the program asserts that the least value is at least ((3 - sqrt 5)/2)/m for all m <= 200.
(b) a = 3/5: the least value is 0 from m = 5 on (exact integers).
"""

import math

from mhb.figlib import FULL, figure, style

GAMMA = (3 - math.sqrt(5)) / 2


def least(val, M):
    out, best = [], math.inf
    for m in range(1, M + 1):
        for b in range(0, m + 1):
            for a in ([-m, m] if b < m else range(-m, m + 1)):
                best = min(best, val(a, b))
        out.append(best)
    return out


A = (math.sqrt(5) - 1) / 2
G = least(lambda a, b: abs(a + b * A), 200)
assert all(v * m >= GAMMA - 1e-12 for m, v in enumerate(G, 1)) and abs(G[0] - 0.381966) < 1e-6
R = [v / 5 for v in least(lambda a, b: abs(5 * a + 3 * b), 8)]
assert R[4:] == [0.0] * 4 and R[3] > 0

LX, LY = math.log10(230), -3.0


def stairs(v):
    pts = [(0.0, math.log10(v[0]))]
    for m in range(1, len(v)):
        x = math.log10(m + 1)
        pts.append((x, pts[-1][1]))
        if v[m] == 0:
            pts.append((x, LY))
            return pts
        pts.append((x, math.log10(v[m])))
    return pts


ALT = ("Two panels with logarithmic scales, the least divisor over m. Left: an accent staircase falls to the right "
       "and stays just above a dashed straight line. Right: a staircase has one step down at m = 2 and at m = 5 "
       "drops vertically to the bottom of the picture.")


@figure("c8-kam-divisors", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def divisors(a, b):
    for c, v in ((a, G), (b, R)):
        c.axes(0, LX, LY, 0, xlabel="m", ylabel="", xticks=(0, 1, 2), xticklabels=("1", "10", "100"), yticks=(-3, -2, -1, 0),
               yticklabels=("0.001", "0.01", "0.1", "1"), origin=(0, LY))
        c.segment((0, math.log10(GAMMA)), (LX, math.log10(GAMMA) - LX), color="muted", width=style.CTRL, dash="dashed")
        c.path(stairs(v), color="accent", width=style.CURVE)
