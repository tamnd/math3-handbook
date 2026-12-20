"""F5, Chapter 12, fig:kolm-berry. The two sides of the inequality in the proof of thm:kolm-uncomputable.

Left: the program of the search B on L, the code of B followed by str(L). Right: the line L and the curve
log_2(L + 1) + c_B for c_B = 10. The program finds their meeting point L_B, the least L with
L >= log_2(L + 1) + c_B, and checks that it is 14.
"""
import math

from f5kolm import num, str_of

from mhb.figlib import FULL, figure, tint

C_B = 10
L_B = next(L for L in range(1, 100) if L >= math.log2(L + 1) + C_B)
assert L_B == 14
L_SHOWN = 5
assert num(str_of(L_SHOWN)) == L_SHOWN and str_of(L_SHOWN) == "10"
assert all(len(str_of(L)) <= math.log2(L + 1) for L in range(1000))

ALT = ("Left: a bar in two parts, the code of the machine B, then the number L in binary. Right: a plot with L "
       "from 0 to 24. The straight line L and the slowly rising curve log base 2 of L plus 1, plus c_B with c_B = "
       "10, meet near L = 14, marked L_B. Right of L_B the line is above the curve.")

X0, SX, SY = 4.6, 0.22, 0.09
LMAX = 24


def pt(L, v):
    return (X0 + SX * L, SY * v)


@figure("f5-kolm-berry", size=(FULL, 1.6), alt=ALT)
def berry(c):
    c.view(-0.3, 10.9, -0.75, 2.6)
    c.path([(0, 1.3), (2.2, 1.3), (2.2, 0.9), (0, 0.9)], closed=True, color="ink", width=0.5,
           fill=tint("accent", 0.7))
    c.label((1.1, 1.1), r"\text{code of } B", pos="center", size="footnotesize")
    c.path([(2.2, 1.3), (3.2, 1.3), (3.2, 0.9), (2.2, 0.9)], closed=True, color="ink", width=0.5, fill="white")
    c.label((2.7, 1.1), r"\mathrm{str}(L)", pos="center", size="footnotesize")
    c.brace((0, 1.4), (2.2, 1.4), label=r"c_B", size="footnotesize")
    c.brace((2.2, 1.4), (3.2, 1.4), label=r"\le \log_2(L + 1)", size="footnotesize")
    c.label((1.6, 0.9), r"\text{prints } x_L \text{ with } C(x_L) > L", pos="below", size="scriptsize",
            color="muted")
    c.path([(X0, 0), (X0 + SX * (LMAX + 0.8), 0)], color="ink", width=0.4, arrow="->")
    c.path([(X0, 0), (X0, SY * (LMAX + 1))], color="ink", width=0.4, arrow="->")
    for L in (0, 8, 16, 24):
        c.tick(pt(L, 0), (0, 1))
        c.label(pt(L, 0), str(L), pos="below", size="scriptsize")
    c.label((X0 + SX * (LMAX + 0.8), 0), "L", pos="right", size="footnotesize")
    c.polyline([pt(0, 0), pt(LMAX, LMAX)], color="ink", width=0.8)
    c.label(pt(LMAX, LMAX), "L", pos="right", size="scriptsize")
    c.curve([pt(L / 10, math.log2(L / 10 + 1) + C_B) for L in range(10 * LMAX + 1)])
    c.label(pt(LMAX, math.log2(LMAX + 1) + C_B), r"\log_2(L + 1) + c_B", pos="right", size="scriptsize",
            color="accent")
    c.helper(pt(L_B, 0), pt(L_B, L_B))
    c.point(pt(L_B, L_B), r=1.8, color="accent")
    c.label(pt(L_B, L_B), f"L_B = {L_B}", pos="below right", size="scriptsize", color="accent")
