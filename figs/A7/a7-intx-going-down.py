"""A7, Chapter 5, fig:intx-going-down. Going down in Z[x] in Z[i][x] from (x, 2 + i) along (0) < (5) < (x, 5).

Left: the chain of Z[x]. Right: the lift from the top down, (x, 2 + i) > (2 + i) > (0). The prime (2 - i) also lies
over (5) but is not inside (x, 2 + i), so it is crossed out. The program checks that 2 - i is not a multiple of
2 + i in Z[i], while 2 + i is, and that both have norm 5.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint


def divides(a, b):
    """Does a divide b in Z[i]? Both are pairs (re, im)."""
    n = a[0] ** 2 + a[1] ** 2
    re = F(b[0] * a[0] + b[1] * a[1], n)
    im = F(b[1] * a[0] - b[0] * a[1], n)
    return re.denominator == 1 and im.denominator == 1


assert divides((2, 1), (2, 1)) and not divides((2, 1), (2, -1))
assert divides((2, 1), (5, 0)) and divides((2, -1), (5, 0))   # both lie over (5)
# modulo (x, 2 + i), i = -2, so 2 - i = 4 is not 0 in F_5: (2 - i) is not inside (x, 2 + i)
assert (2 - (-2)) % 5 == 4

ALT = ("Two columns of primes. Left, Z[x]: (0), (5) and (x, 5) from bottom to top. Right, Z[i][x]: (x, 2 + i) at "
       "the top, then (2 + i) below it and (0) at the bottom, with accent arrows pointing down, numbered 1 and 2. "
       "Beside (2 + i) the prime (2 - i) is drawn hollow and crossed out. Dashed lines join the levels.")

COL = "accent"
LX, RX = 0.0, 2.6
YS = [0.0, 0.9, 1.8]


@figure("a7-intx-going-down", size=(WIDE * 0.9, 2.1), alt=ALT)
def going_down(c):
    for k, (y, name) in enumerate(zip(YS, ["(0)", "(5)", "(x, 5)"])):
        c.point((LX, y), name, pos="left", color="ink", size="footnotesize")
        if k:
            c.segment((LX, YS[k - 1] + 0.12), (LX, y - 0.12), color="muted", width=0.6)
    for y, name in zip(YS, ["(0)", "(2 + i)", "(x, 2 + i)"]):
        c.point((RX, y), name, pos="right", color=COL, size="footnotesize")
        c.segment((RX - 0.1, y), (LX + 0.1, y), color=tint(COL, 0.5), width=0.5, dash="dashed")
    for k, n in ((2, 1), (1, 2)):
        c.arrow((RX, YS[k] - 0.12), (RX, YS[k - 1] + 0.12), color=COL, width=0.8)
        c.label((RX - 0.06, (YS[k - 1] + YS[k]) / 2), str(n), pos="left", size="scriptsize", color="muted")
    bx = RX + 1.7
    c.point((bx, 0.9), color="muted", hollow=True)
    c.label((bx + 0.2, 0.9), "(2 - i)", pos="right", size="footnotesize", color="muted")
    c.segment((bx - 0.12, 0.78), (bx + 0.12, 1.02), color="ink", width=0.7)
    c.segment((bx - 0.12, 1.02), (bx + 0.12, 0.78), color="ink", width=0.7)
    c.label((LX, -0.3), r"\mathbb{Z}[x]", pos="below", size="footnotesize", color="muted")
    c.label((RX, -0.3), r"\mathbb{Z}[i][x]", pos="below", size="footnotesize", color="muted")
