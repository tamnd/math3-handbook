"""G1, Chapter 11, fig:cplt-continued-fraction. The first two partial quotients of an irrational in (0, 1).

The top line is [0, 1], cut at the points 1/n into the intervals (1/(n+1), 1/n) where the first partial quotient
a_1 is n. The interval (1/3, 1/2), where a_1 = 2, is drawn again below at a larger scale and cut at the points
1/(2 + 1/m) into the intervals where a_2 = m. These intervals run from 1/3 towards 1/2. The program checks that
the cut points are in order.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

TOP = [Fr(1, n) for n in range(1, 9)]  # 1, 1/2, ..., 1/8
assert all(a > b for a, b in zip(TOP, TOP[1:]))
LO, HI = Fr(1, 3), Fr(1, 2)
CUTS = [1 / (2 + Fr(1, m)) for m in range(1, 8)]  # 1/3, 2/5, 3/7, ...
assert CUTS[0] == LO and all(a < b < HI for a, b in zip(CUTS, CUTS[1:]))
W = 9.0  # width of the top line
Y0, Y1 = 1.0, 0.0
ALT = ("Two horizontal lines. The top line runs from 0 to 1 and is cut at 1/2, 1/3, 1/4 and so on, the cuts "
       "crowding towards 0; the pieces between 1/2 and 1, between 1/3 and 1/2 and between 1/4 and 1/3 are labelled "
       "a_1 = 1, 2, 3. The piece from 1/3 to 1/2 is shaded, and dashed lines join its ends to the bottom line, which "
       "shows it enlarged and cut at 2/5, 3/7, 4/9 and so on, crowding towards 1/2, with pieces labelled a_2 = 1, "
       "2, 3.")


def bx(t):
    return W * float((t - LO) / (HI - LO))


@figure("g1-cplt-continued-fraction", size=(FULL * 0.9, 1.7), aspect="auto", alt=ALT)
def continued_fraction(c):
    c.segment((0, Y0), (W, Y0), color="ink", width=0.8)
    c.region([(W * float(LO), Y0 - 0.06), (W * float(HI), Y0 - 0.06), (W * float(HI), Y0 + 0.06),
              (W * float(LO), Y0 + 0.06)], color="accent", k=0.6)
    for t in [Fr(0)] + TOP:
        h = 0.12 if t >= Fr(1, 4) or t == 0 else 0.06
        c.segment((W * float(t), Y0 - h), (W * float(t), Y0 + h), color="ink", width=0.6)
    for t, s in [(Fr(0), "0"), (Fr(1), "1"), (Fr(1, 2), r"\tfrac12"), (Fr(1, 3), r"\tfrac13"),
                 (Fr(1, 4), r"\tfrac14")]:
        c.label((W * float(t), Y0 - 0.12), s, pos="below", size="scriptsize")
    for n in (1, 2, 3):
        mid = W * float((Fr(1, n) + Fr(1, n + 1)) / 2)
        c.label((mid, Y0 + 0.1), f"a_1 = {n}" if n == 1 else str(n), pos="above", size="scriptsize")
    c.segment((W * float(LO), Y0 - 0.45), (0, Y1 + 0.15), color="muted", width=0.5, dash="dashed")
    c.segment((W * float(HI), Y0 - 0.45), (W, Y1 + 0.15), color="muted", width=0.5, dash="dashed")
    c.segment((0, Y1), (W, Y1), color="accent", width=0.8)
    for t in CUTS + [HI]:
        c.segment((bx(t), Y1 - 0.1), (bx(t), Y1 + 0.1), color="accent", width=0.6)
    for t, s in [(CUTS[0], r"\tfrac13"), (CUTS[1], r"\tfrac25"), (CUTS[2], r"\tfrac37"), (CUTS[3], r"\tfrac49"),
                 (HI, r"\tfrac12")]:
        c.label((bx(t), Y1 - 0.1), s, pos="below", size="scriptsize")
    for m in (1, 2, 3):
        mid = (bx(CUTS[m - 1]) + bx(CUTS[m])) / 2
        c.label((mid, Y1 + 0.08), f"a_2 = {m}" if m == 1 else str(m), pos="above", size="scriptsize")
    c.view(-0.3, W + 0.3, Y1 - 0.5, Y0 + 0.45)
