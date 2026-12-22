"""A7, Chapter 8, fig:acmp-krull. The powers of (2) in Z shrink to 0, and the powers of m in a ring with m^2 = m do not.

Left: the bar of (2^n) has the length 2^(1-n), and only 0 is in all of them. Right: A is the local ring of the
polynomials in x, x^(1/2), x^(1/4), ...; x lies in each power of m, since x = (x^(1/2^j))^(2^j). The program checks both.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

N = 5
LEN = [2.0 ** (1 - n) for n in range(1, N + 1)]
assert all(b == a / 2 for a, b in zip(LEN, LEN[1:]))
assert all(any(a % 2 ** n for n in range(12)) for a in range(1, 1000))   # an integer a > 0 leaves some power of (2)
assert all(any(2 ** j >= n and F(1, 2 ** j) * 2 ** j == 1 for j in range(6)) for n in range(1, N + 1))   # x is in m^n

ALT = ("Two stacks of five bars. Left: the bars (2), (4), (8), (16) and (32) get half as long in each step, and a dotted "
       "line through the point 0 crosses all of them. Right: the bars m, m^2, m^3, m^4 and m^5 have the same length, and "
       "each has a dot. A dotted line joins the dots, and x stands below it.")
COL = "accent"
DY, H, XR = 0.42, 0.11, 3.2


@figure("a7-acmp-krull", size=(FULL * 0.95, 2.2), alt=ALT)
def krull(c):
    bottom = -(N - 1) * DY - 0.32
    for n in range(1, N + 1):
        y = -(n - 1) * DY
        w = 0.95 * LEN[n - 1]
        c.rounded_rect(-w, y - H, w, y + H, 0.03, color=COL, width=0.6, fill=tint(COL, 0.75))
        c.label((-1.35, y), f"({2 ** n})", pos="center", size="footnotesize")
        c.rounded_rect(XR - 0.95, y - H, XR + 0.95, y + H, 0.03, color=COL, width=0.6, fill=tint(COL, 0.75))
        c.label((XR - 1.35, y), r"\mathfrak{m}" + (f"^{n}" if n > 1 else ""), pos="center", size="footnotesize")
    c.segment((0, H + 0.12), (0, bottom), color="ink", width=0.7, dash="dotted")
    c.label((0, bottom), "0", pos="below", size="footnotesize")
    xp = XR + 0.45
    c.segment((xp, H + 0.12), (xp, bottom), color="ink", width=0.7, dash="dotted")
    c.label((xp, bottom), "x", pos="below", size="footnotesize")
    for n in range(N):
        c.point((0, -n * DY), r=1.6)
        c.point((xp, -n * DY), r=1.6)
