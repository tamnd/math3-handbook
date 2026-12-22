"""N13, Chapter 4, fig:hcz-good-bad. The decomposition f = g + b of a step function on [0, 8) at the height 1.

The values of f on the unit intervals are 0.5, 2.5, 0.5, 0, 0, 0.5, 4, 0. The stopping intervals are [0, 2) with the mean 3/2
and [4, 8) with the mean 9/8. The mean over [0, 8) is 1, which is not above the height.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

F = [Fr(1, 2), Fr(5, 2), Fr(1, 2), Fr(0), Fr(0), Fr(1, 2), Fr(4), Fr(0)]


def stopping(lo=0, s=8):
    if sum(F[lo:lo + s]) > s:
        return [(lo, s)]
    return [] if s == 1 else stopping(lo, s // 2) + stopping(lo + s // 2, s // 2)


RUNS = stopping()
G = F[:]
for lo, s in RUNS:
    G[lo:lo + s] = [sum(F[lo:lo + s]) / s] * s
B = [a - b for a, b in zip(F, G)]
assert RUNS == [(0, 2), (4, 4)] and G[0] == Fr(3, 2) and G[4] == Fr(9, 8) and sum(F) == 8
assert sum(B[0:2]) == 0 == sum(B[4:8]) and B[2:4] == [0, 0] and max(G) <= 2

ALT = ("Three graphs of step functions on the interval from 0 to 8, with the intervals from 0 to 2 and from 4 to 8 shaded and "
       "a dashed line at the height 1. Left: f with a peak of height 4. Middle: g, flat on each shaded interval at 3/2 and "
       "9/8. Right: b, with positive and negative steps on the shaded intervals and 0 between them.")


@figure("n13-hcz-good-bad", size=(FULL * 0.95, 1.9), panels=3, share=True, aspect="auto", alt=ALT)
def good_bad(*panels):
    for c, H, name in zip(panels, (F, G, B), ("f", "g", "b")):
        for lo, s in RUNS:
            c.region([(lo, -1.6), (lo + s, -1.6), (lo + s, 4.3), (lo, 4.3)], color="muted", k=0.85)
        c.axes(0, 8, -1.6, 4.3, xlabel="", ylabel="", xticks=[2, 4, 8], yticks=[-1, 1, 2, 3, 4], over=0.25, zero="",
               bare=("x4",) if name == "b" else ())
        if name == "b":
            c.label((4, 0), "4", pos="above right", size="footnotesize", gap=1.5)
        c.segment((0, 1), (8, 1), color="muted", width=0.8, dash="dashed")
        for k, v in enumerate(H):
            c.segment((k, float(v)), (k + 1, float(v)), color="accent", width=1.6)
            if k and H[k - 1] != v:
                c.segment((k, float(H[k - 1])), (k, float(v)), color="accent", width=0.5)
        c.caption = f"${name}$"
