"""F5, Chapter 12, fig:kolm-omega. The lower approximations Omega_{H, s} for s = 1, ..., 1024.

H is the prefix-free machine of the text that on the code of str(e) runs P_e on the empty input. Omega_{H, s} is the
sum of 2^-(2|str(e)| + 1) over the e that have entered by stage s; e enters at stage max(e + 1, t) if P_e halts after
t steps, with t at most 1024. The program computes the stages with omega_stages, the mirror of OmegaStages in
omega.go, as exact fractions, and checks the values that the text quotes.
"""
import math
from fractions import Fraction

from f5kolm import omega_stages

from mhb.figlib import FULL, figure, tint

S = 1024
OM = omega_stages(S)
assert OM[1] == Fraction(1, 2) and OM[4] == Fraction(25, 32) and OM[64] == Fraction(8017, 8192)
assert OM[1024] == Fraction(2078365, 2097152) and f"{float(OM[1024]):.6f}" == "0.991042"
assert next(s for s in range(S + 1) if OM[s] >= Fraction(3, 4)) == 3
assert next(s for s in range(S + 1) if OM[s] >= Fraction(7, 8)) == 7
assert all(OM[s] <= OM[s + 1] < 1 for s in range(S))

ALT = ("A rising staircase. The stage s runs from 1 to 1024 on a logarithmic scale, and the height is Omega_{H, s} "
       "from 0.5 to 1. The steps are large at first: 1/2 at s = 1, 25/32 at s = 4, 8017/8192 at s = 64. Later they "
       "are small, and at s = 1024 the height is about 0.991042, below the dashed line at 1.")

SX, Y0, SY = 0.95, 0.5, 6.0


def pt(s, v):
    return (SX * math.log2(s), SY * (float(v) - Y0))


@figure("f5-kolm-omega", size=(FULL, 1.8), alt=ALT)
def omega(c):
    c.view(-1.2, 11.6, -0.55, 3.35)
    c.path([(-0.3, 0), (SX * 10.6, 0)], color="ink", width=0.4, arrow="->")
    c.path([(-0.3, 0), (-0.3, SY * 0.53)], color="ink", width=0.4, arrow="->")
    for k in range(0, 11, 2):
        c.tick((SX * k, 0), (0, 1))
        c.label((SX * k, 0), str(2 ** k), pos="below", size="scriptsize")
    c.label((SX * 10.6, 0), "s", pos="right", size="footnotesize")
    for v, t in ((0.5, "1/2"), (0.75, "3/4"), (1.0, "1")):
        c.tick((-0.3, SY * (v - Y0)), (1, 0))
        c.label((-0.3, SY * (v - Y0)), t, pos="left", size="scriptsize")
    c.segment(pt(1, 1), pt(S, 1), color="muted", width=0.4, dash="dashed")
    steps = []
    for s in range(1, S + 1):
        steps.append(pt(s, OM[s]))
        if s < S:
            steps.append(pt(s + 1, OM[s]))
    c.curve(steps, width=0.9)
    for s, t in ((4, "25/32"), (64, "8017/8192")):
        c.point(pt(s, OM[s]), r=1.6, color="accent")
        c.label(pt(s, OM[s]), t, pos="below right", size="scriptsize")
    c.point(pt(S, OM[S]), r=1.6, color="accent")
    c.label(pt(S, OM[S]), r"\approx 0.991042", pos="below left", size="scriptsize")
    c.label((-0.3, SY * 0.53), r"\Omega_{H, s}", pos="right", size="footnotesize")
