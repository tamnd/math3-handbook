"""D5, Chapter 9, fig:rmc-decode. The transform of a received word of RM(1, 5) with 7 errors.

The word of 1 + x_1 + x_3 is sent and the letters at the points 1, 6, 11, 14, 19, 24, 30 are wrong. The list is the one
that the tests of examples/D5/reedmuller print.
"""

from mhb.figlib import FULL, figure, tint

BAD = {1, 6, 11, 14, 19, 24, 30}
Y = [(1 + (x & 1) + (x >> 2 & 1) + (x in BAD)) % 2 for x in range(32)]
F = [sum((-1) ** (Y[x] + bin(a & x).count("1")) for x in range(32)) for a in range(32)]
assert F == [-10, 2, 10, 6, 2, -18, -2, -6, -2, 2, -6, -2, -6, -2, -2, 2,
             -6, -2, -2, 2, -2, 2, -6, -2, 2, -2, -2, 10, 6, 2, -6, 6]
assert sum(v * v for v in F) == 32 * 32 and max(abs(v) for a, v in enumerate(F) if a != 5) == 10

ALT = ("A bar chart of 32 values. The bar at the number 5 goes down to -18. All other bars lie between -10 and 10, inside "
       "a shaded band from -14 to 14.")


@figure("d5-rmc-decode", size=(FULL, 2.4), alt=ALT)
def draw(c):
    s = 0.4
    c.polygon([(-0.7, -14 * s), (31.7, -14 * s), (31.7, 14 * s), (-0.7, 14 * s)], fill=tint("light", 0.4),
              color="light", width=0.3)
    c.segment((-0.7, 0), (31.7, 0), color="muted", width=0.5)
    for a, v in enumerate(F):
        c.segment((a, 0), (a, v * s), color="accent" if a == 5 else "ink", width=3.2)
    for v in (-14, 0, 14):
        c.label((-0.9, v * s), str(v), pos="left", size="scriptsize", gap=1)
    c.label((5.4, -17 * s), "\\widehat{F}(1, 0, 1, 0, 0) = -18", pos="right", size="scriptsize", gap=2, color="accent")
    for a in (0, 10, 15, 20, 25, 31):
        c.label((a, 14 * s + 0.2), str(a), pos="above", size="scriptsize", gap=1)
    c.label((5, 14 * s + 0.2), "5", pos="above", size="scriptsize", gap=1, color="accent")
