"""A7, Chapter 3, fig:nart-opening. Chains of ideals in Z and in Z/12.

Left: a rising chain (12) < (6) < (3) < (1) in Z stops at the whole ring. Middle: the falling chain (2) > (4) > (8) >
(16) > ... in Z never stops. Right: in Z/12 the same falling chain stops, since (8) = (4) there. The program checks
the inclusions, that the powers of 2 give distinct ideals of Z, and that they give the same ideal of Z/12 from 4 on.
"""

from math import gcd

from mhb.figlib import WIDE, figure, tint

RISE = [12, 6, 3, 1]
assert all(RISE[i] % RISE[i + 1] == 0 and RISE[i] != RISE[i + 1] for i in range(3))   # (a) < (b) when b | a, b != a
FALL = [2, 4, 8, 16]
assert len(set(FALL)) == 4   # distinct generators up to sign, so distinct ideals of Z


def ideal12(a):
    """The ideal (a) of Z/12 as a set of residues."""
    return frozenset(a * t % 12 for t in range(12))


assert ideal12(2) > ideal12(4) == ideal12(8) == ideal12(16)
assert ideal12(4) == ideal12(gcd(4, 12))

ALT = ("Three columns of dots joined by arrows. Left column, labeled 'rising in Z': (12), (6), (3), (1) from the bottom "
       "up, ending at a bar. Middle column, labeled 'falling in Z': (2), (4), (8), (16) from the top down, trailing off "
       "in dots. Right column, labeled 'falling in Z/12': (2), (4), then (8) = (4), ending at a bar.")

COL = "accent"
YS = [0.25, 0.75, 1.25, 1.75]


@figure("a7-nart-opening", size=(WIDE, 2.3), alt=ALT)
def opening(c):
    cols = [(0.6, "rising in $\\mathbb{Z}$"), (2.1, "falling in $\\mathbb{Z}$"), (3.6, "falling in $\\mathbb{Z}/12$")]
    x0, x1, x2 = (x for x, _ in cols)
    for i, a in enumerate(RISE):
        c.point((x0, YS[i]), f"({a})", pos="right", color=COL)
        if i < 3:
            c.arrow((x0, YS[i] + 0.08), (x0, YS[i + 1] - 0.08), color=tint(COL, 0.4), width=0.6)
    c.segment((x0 - 0.15, YS[3] + 0.12), (x0 + 0.15, YS[3] + 0.12), color="ink", width=0.9)
    for i, a in enumerate(FALL):
        c.point((x1, YS[3 - i]), f"({a})", pos="right", color=COL)
        if i < 3:
            c.arrow((x1, YS[3 - i] - 0.08), (x1, YS[2 - i] + 0.08), color=tint(COL, 0.4), width=0.6)
    for k in range(3):
        c.point((x1, YS[0] - 0.12 - 0.07 * k), color="muted", r=0.6)
    for i, lab in enumerate(["(2)", "(4)", "(8) = (4)"]):
        c.point((x2, YS[3 - i]), lab, pos="right", color=COL)
        if i < 2:
            c.arrow((x2, YS[3 - i] - 0.08), (x2, YS[2 - i] + 0.08), color=tint(COL, 0.4), width=0.6)
    c.segment((x2 - 0.15, YS[1] - 0.12), (x2 + 0.15, YS[1] - 0.12), color="ink", width=0.9)
    for x, words in cols:
        c.text((x + 0.25, 2.15), words, pos="center", size="footnotesize")
