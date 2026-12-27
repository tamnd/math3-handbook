"""F8 Chapter 4, fig:qelm-interval. The conditions a < 2x, b < 3x, x < c in an ordered divisible group.

The values are a = 1, b = 3, c = 2 in Q. The program checks on fractions with the denominator 60 that the conditions
hold if and only if 3a, 2b < 6x < 6c, and if and only if 1 < x < 2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

A, B, C = 1, 3, 2
LOWER, UPPER = {"3a": 3 * A, "2b": 2 * B}, 6 * C
assert LOWER == {"3a": 3, "2b": 6} and UPPER == 12 and max(LOWER.values()) < UPPER
for k in range(-60, 181):
    x = Fraction(k, 60)
    holds = A < 2 * x and B < 3 * x and x < C
    assert holds == (max(LOWER.values()) < 6 * x < UPPER) == (1 < x < 2)

ALT = ("Two parallel lines. The upper line carries the numbers 6x with the marks 3a = 3, 2b = 6 and 6c = 12. Above "
       "it three arrows show the conditions: to the right from 3a and from 2b, and to the left from 6c. The part "
       "from 6 to 12 is thick. The lower line carries x, and the part from 1 to 2 is thick under it.")


@figure("f8-qelm-interval", size=(FULL * 0.95, 2.3), alt=ALT)
def interval(c):
    s = 0.62
    top, low = 0.0, -1.35
    pale = tint("accent", 0.88)
    c.polygon([(6 * s, top), (12 * s, top), (12 * s, low), (6 * s, low)], fill=pale, color=pale, width=0.1)
    for y, name in ((top, "6x"), (low, "x")):
        c.arrow((-0.4, y), (15.2 * s, y), width=0.6)
        c.label((15.2 * s, y), name, pos="right", gap=4)
        c.segment((6 * s, y), (12 * s, y), color="accent", width=2.2)
        for v in (6, 12):
            c.point((v * s, y), r=2.4, hollow=True, color="accent")
    for v in range(0, 15):
        c.tick((v * s, top))
        if v % 6 == 0:
            c.tick((v * s, low))
            c.label((v * s, low), str(v // 6), pos="below", size="small", gap=6)
    c.label((0, top), "0", pos="below", size="small", gap=6)
    for v, t in ((3, "3a"), (6, "2b"), (12, "6c")):
        c.label((v * s, top), t, pos="below left" if v == 6 else ("below right" if v == 12 else "below"), size="small", gap=5)
    for y, v, w, t, pos in ((0.45, 3, 8.4, "3a < 6x", "left"), (0.95, 6, 11.4, "2b < 6x", "left"),
                            (1.45, 12, 5.0, "6x < 6c", "right")):
        c.segment((v * s, top), (v * s, y), color="light", width=0.5)
        c.arrow((v * s, y), (w * s, y), width=0.8)
        c.label((v * s, y), t, pos=pos, size="small", gap=4)
