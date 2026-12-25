"""A7, Chapter 5, fig:intx-going-up. Going up in Z[x] in Z[i][x] along the chain (0) < (x) < (x, 5).

Left: the chain of Z[x]. Right: the lifted chain (0) < (x) < (x, 2 + i), with the second choice (x, 2 - i) at the top.
Dashed lines join each prime of Z[i][x] to the prime of Z[x] below it. The program checks that 2 + i and 2 - i have
norm 5, so both tops contract to (x, 5), and that they are not associates, so the two choices differ.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint


def norm(a, b):
    return a * a + b * b


assert norm(2, 1) == norm(2, -1) == 5
# (2 - i)/(2 + i) = (2 - i)^2 / 5 = (3 - 4i)/5 is not in Z[i], so (2 + i) and (2 - i) are different primes
q = (F(3, 5), F(-4, 5))
assert q[0].denominator != 1 and q not in [(1, 0), (-1, 0), (0, 1), (0, -1)]

ALT = ("Two columns of primes. Left, Z[x]: (0), (x) and (x, 5) from bottom to top, joined by upward lines. Right, "
       "Z[i][x]: (0) and (x), then (x, 2 + i) and (x, 2 - i) side by side at the top. Accent arrows go up the right "
       "column, numbered 1 and 2, and dashed lines join each prime of that column to the prime of Z[x] at the same "
       "height. The prime (x, 2 - i) is a hollow dot, and a dotted line joins it to (x).")

COL = "accent"
LX, RX = 0.0, 2.6
YS = [0.0, 0.9, 1.8]


@figure("a7-intx-going-up", size=(WIDE * 0.9, 2.1), alt=ALT)
def going_up(c):
    left = ["(0)", "(x)", "(x, 5)"]
    for k, (y, name) in enumerate(zip(YS, left)):
        c.point((LX, y), name, pos="left", color="ink", size="footnotesize")
        if k:
            c.segment((LX, YS[k - 1] + 0.12), (LX, y - 0.12), color="muted", width=0.6)
    right = [(RX, 0.0, "(0)"), (RX, 0.9, "(x)"), (RX, 1.8, "(x, 2 + i)")]
    for x, y, name in right:
        c.point((x, y), name, pos="right", color=COL, size="footnotesize")
        c.segment((x - 0.1, y), (LX + 0.1, y), color=tint(COL, 0.5), width=0.5, dash="dashed")
    for k in (1, 2):
        c.arrow((RX, YS[k - 1] + 0.12), (RX, YS[k] - 0.12), color=COL, width=0.8)
        c.label((RX + 0.06, (YS[k - 1] + YS[k]) / 2), str(k), pos="right", size="scriptsize", color="muted")
    c.point((RX + 1.4, 1.8), "(x, 2 - i)", pos="right", color=COL, hollow=True, size="footnotesize")
    c.segment((RX + 0.08, 0.99), (RX + 1.33, 1.72), color=tint(COL, 0.5), width=0.5, dash="dotted")
    c.label((LX, -0.3), r"\mathbb{Z}[x]", pos="below", size="footnotesize", color="muted")
    c.label((RX, -0.3), r"\mathbb{Z}[i][x]", pos="below", size="footnotesize", color="muted")
