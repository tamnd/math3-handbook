"""N6, Chapter 1, fig:riem-volterra. Where the derivative of Volterra's function misbehaves.

(a) The fat Cantor stages of N3, Section 13.4: S_0 = [0, 1], and S_k comes from S_(k-1) by removing an open
interval of length 4^(-k) from the middle of each of its 2^(k-1) pieces. The length of S_k is 1/2 + 2^(-k-1), so
the limit S has length 1/2. The rows show S_0, ..., S_5.
(b) Near the left end a of each removed interval, Volterra's function is V(x) = (x - a)^2 sin(1/(x - a)). Writing
u = x - a, the panel draws 8 V (ink) and V'(x) = 2u sin(1/u) - cos(1/u) (accent) for 1/150 < u < 1/4. V is
squeezed to 0 at a, while V' swings between values near -1 and 1 however close to a one looks. The ends a lie
dense in S, so V' is discontinuous at every point of S.

The program builds the stages with exact fractions and checks their lengths, and samples the graphs in the
variable 1/u so that the fast swings near a are drawn.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def stages(n):
    out = [[(Fraction(0), Fraction(1))]]
    for k in range(1, n + 1):
        gap = Fraction(1, 4 ** k)
        nxt = []
        for lo, hi in out[-1]:
            mid = (lo + hi) / 2
            nxt += [(lo, mid - gap / 2), (mid + gap / 2, hi)]
        out.append(nxt)
    return out


S = stages(5)
for k, row in enumerate(S):
    assert sum(hi - lo for lo, hi in row) == Fraction(1, 2) + Fraction(1, 2 ** (k + 1))
    assert all(hi > lo for lo, hi in row)

TS = [4 + 0.05 * j for j in range(2921)]
US = [1 / t for t in TS]
assert abs(US[-1] - 1 / 150) < 1e-9
V8 = [(u, 8 * u * u * math.sin(1 / u)) for u in US]
DV = [(u, 2 * u * math.sin(1 / u) - math.cos(1 / u)) for u in US]
assert max(abs(v) for _, v in V8) < 0.5 and min(v for _, v in DV) < -0.95 and max(v for _, v in DV) > 0.95
ALT = ("Two panels. Left: six rows of intervals; the top row is [0, 1], and each row below has a gap cut from the "
       "middle of every piece of the row above, the gaps shrinking fast. Right: two graphs over a short interval "
       "starting at a; a small wave that flattens to 0 at a, and a curve that swings up and down between -1 and 1 "
       "faster and faster as it nears a.")


@figure("n6-riem-volterra", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def volterra(a, b):
    for k, row in enumerate(S):
        y = -0.3 * k
        for lo, hi in row:
            a.segment((float(lo), y), (float(hi), y), color="ink", width=1.6)
        a.label((1.0, y), f"S_{k}", pos="right", size="footnotesize", gap=5)
    a.label((0, 0), "0", pos="above", size="footnotesize")
    a.label((1, 0), "1", pos="above", size="footnotesize")
    a.caption = r"$|S_k| = \tfrac12 + 2^{-k-1}$"
    b.axes(0, 0.27, -1.2, 1.2, xlabel="x", ylabel="", xticks=[0], yticks=[-1, 1], xticklabels=["a"],
           yticklabels=["-1", "1"], zero="", over=0.03)
    b.label((0, 0), "a", pos="below left", size="footnotesize")
    b.path(DV, color="accent", width=0.35)
    b.path(V8, color="ink", width=0.9)
    b.label(DV[0], "V'", pos="right", color="accent", size="footnotesize")
    b.label(V8[0], "8V", pos="right", size="footnotesize")
    b.caption = r"near the end $a$ of a gap"
