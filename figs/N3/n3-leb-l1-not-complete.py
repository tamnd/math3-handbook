"""N3, Chapter 13, fig:leb-l1-not-complete.

(a) The step function phi_2, the indicator of the stage S_2 of the fat Cantor set, and, shaded, the four open middle
intervals of length 1/64 that stage 3 removes, where phi_2 = 1 and phi_3 = 0. The shaded area is the distance
d_1(phi_2, phi_3) = 2^(-3) - 2^(-4) = 1/16. (b) The integrals of phi_k, which are 1/2 + 2^(-k-1) for k = 0, ..., 8,
with the dashed line at 1/2.

The method: the program builds the stages exactly, checks the integrals and the shaded area.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def stages(kmax):
    out = [[(Fr(0), Fr(1))]]
    for k in range(1, kmax + 1):
        g = Fr(1, 4 ** k)
        nxt = []
        for lo, hi in out[-1]:
            m = (lo + hi) / 2
            nxt += [(lo, m - g / 2), (m + g / 2, hi)]
        out.append(nxt)
    return out


ST = stages(8)
INT = [sum(hi - lo for lo, hi in s) for s in ST]
assert INT == [Fr(1, 2) + Fr(1, 2 ** (k + 1)) for k in range(9)]
GAP3 = [(ST[3][2 * i][1], ST[3][2 * i + 1][0]) for i in range(4)]
assert sum(g1 - g0 for g0, g1 in GAP3) == INT[2] - INT[3] == Fr(1, 16)
ALT = ("Two panels. Left: a step function equal to 1 on four intervals of [0, 1] and 0 on the three gaps between "
       "them; a thin shaded strip sits in the middle of each of the four intervals. Right: nine dots for k = 0 to "
       "8, falling from 1 at k = 0 towards a dashed line at height 1/2.")


@figure("n3-leb-l1-not-complete", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def l1(a, b):
    a.axes(0, 1.1, 0, 1.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1],
           xticklabels=[r"\tfrac12", "1"])
    for g0, g1 in GAP3:
        a.region([(float(g0), 0), (float(g1), 0), (float(g1), 1), (float(g0), 1)], color="series2", k=0.6,
                 edge="series2", width=0.4)
    pts = []
    for lo, hi in ST[2]:
        pts += [(float(lo), 0), (float(lo), 1), (float(hi), 1), (float(hi), 0)]
    a.polyline(pts, color="series1", width=1.1)
    a.label((float(ST[2][3][1]), 1), r"\varphi_2", pos="above left", size="footnotesize", color="series1")
    b.axes(0, 8.8, 0, 1.15, xlabel="k", ylabel="", xticks=[0, 4, 8], yticks=[0.5, 1],
           xticklabels=["0", "4", "8"], yticklabels=[r"\tfrac12", "1"])
    b.segment((0, 0.5), (8.8, 0.5), color="muted", width=0.6, dash="dashed")
    for k, v in enumerate(INT):
        b.point((k, float(v)), r=1.6, color="series1")
