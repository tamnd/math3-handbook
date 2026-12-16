"""C1, Chapter 1, fig:flp-opening. The numbers of a toy floating point system on a line.

The system has base 2, precision p = 3 and exponents from -1 to 2. Its positive normal numbers are (1.d1 d2)_2 2^e,
four in each interval [2^e, 2^(e+1)), and its subnormal numbers are (0.d1 d2)_2 2^-1. The program lists them with
exact fractions, checks that the gap is 2^(e-2) in each interval and 1/8 below 1/2, and rounds two real numbers to
the nearest: 2.7 goes to 2.5, and 5.5, halfway between 5 and 6, goes to 6, whose last digit is even.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

P, EMIN, EMAX = 3, -1, 2
NORMAL = [Fr(4 + k, 4) * Fr(2) ** e for e in range(EMIN, EMAX + 1) for k in range(4)]
SUB = [Fr(k, 4) * Fr(2) ** EMIN for k in range(1, 4)]
ALLP = sorted(SUB + NORMAL)
assert len(NORMAL) == 16 and max(NORMAL) == 7 and min(NORMAL) == Fr(1, 2) and SUB == [Fr(1, 8), Fr(1, 4), Fr(3, 8)]
for e in range(EMIN, EMAX + 1):   # the gap in [2^e, 2^(e+1)) is 2^(e-2)
    xs = [x for x in ALLP if Fr(2) ** e <= x < Fr(2) ** (e + 1)]
    assert {b - a for a, b in zip(xs, xs[1:])} == {Fr(2) ** (e - 2)}


def fl(x):
    """Round to nearest, ties to the number whose last binary digit is even."""
    xs = [0] + ALLP
    lo = max(y for y in xs if y <= x)
    hi = min(y for y in xs if y >= x)
    if x - lo != hi - x:
        return lo if x - lo < hi - x else hi
    e = max(k for k in range(EMIN, EMAX + 1) if Fr(2) ** k <= lo)
    m = lo / Fr(2) ** (e - 2)          # the integer 4..7 of lo
    return lo if m % 2 == 0 else hi


assert fl(Fr(27, 10)) == Fr(5, 2) and fl(Fr(11, 2)) == 6

ALT = ("A number line from 0 to 7 with a tick at each number of the toy system. Three subnormal numbers 1/8, 1/4, 3/8 "
       "are hollow dots near 0. Then come four numbers between 1/2 and 1, four between 1 and 2, four between 2 and 4 "
       "and four between 4 and 8, the last of them 7; the gaps double from one group to the next, as the braces "
       "show. Two arrows show rounding: 2.7 goes to 2.5, and 5.5 goes to 6.")


@figure("c1-flp-opening", size=(FULL, 1.45), aspect="auto", alt=ALT)
def opening(c):
    c.segment((-0.1, 0), (7.45, 0), width=0.5, arrow="->")
    c.point((0, 0), "0", pos="below", r=1.4)
    for x in SUB:
        c.point((float(x), 0), color="accent", hollow=True, r=1.3)
    for x in NORMAL:
        lab = str(int(x)) if x in (1, 2, 4, 7) else ("1/2" if x == Fr(1, 2) else None)
        c.point((float(x), 0), lab, pos="below", r=1.4)
    gaps = [(0, Fr(1, 2), "1/8"), (Fr(1, 2), 1, "1/8"), (1, 2, "1/4"), (2, 4, "1/2"), (4, 8, "1")]
    for a, b, g in gaps:
        b = min(Fr(b), Fr(7))
        c.brace((float(a) + 0.02, 0.25), (float(b) - 0.02, 0.25), r"\text{gap } " + g if a == 4 else g,
                size="footnotesize")
    for x, y in [(2.7, 2.5), (5.5, 6.0)]:
        c.point((x, -0.95), str(x), pos="below", color="accent", r=1.2)
        c.arrow((x, -0.85), (y, -0.12), color="accent", width=0.5)
    c.view(-0.3, 7.6, -1.5, 1.0)
