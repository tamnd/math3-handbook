"""C9, Chapter 5, fig:rsac-rabin. The map x -> x^2 on the 12 units modulo 21, four to one.

The program computes the units, groups them by their square, and asserts the groups of the caption.
"""

from math import gcd

from mhb.figlib import figure

N = 21
UNITS = [x for x in range(1, N) if gcd(x, N) == 1]
GROUPS = {}
for x in UNITS:
    GROUPS.setdefault(x * x % N, []).append(x)
assert GROUPS == {1: [1, 8, 13, 20], 4: [2, 5, 16, 19], 16: [4, 10, 11, 17]}
assert len(UNITS) == 12

ALT = ("Twelve numbers in a column on the left, the units modulo 21, in three groups of four: 1, 8, 13, 20, then 2, "
       "5, 16, 19, then 4, 10, 11, 17. Three numbers in a column on the right: 1, 4 and 16. An arrow goes from each "
       "unit to its square, so four arrows end at each number on the right.")


@figure("c9-rsac-rabin", size=(3.4, 2.6), aspect="auto", alt=ALT)
def rabin(c):
    c.view(-1.0, 7.0, 0.5, 14.0)
    y = 13.0
    for sq in (1, 4, 16):
        ys = []
        for x in GROUPS[sq]:
            c.point((0, y), color="ink", r=1.5)
            c.label((0, y), str(x), pos="left", size="footnotesize", gap=4)
            ys.append(y)
            y -= 1.0
        target = (5.5, sum(ys) / 4)
        for yy in ys:
            c.arrow((0.25, yy), (5.25, target[1]), color="muted")
        c.point(target, color="accent", r=2.2)
        c.label(target, str(sq), pos="right", size="footnotesize", color="accent", gap=4)
        y -= 0.5
    c.label((0, 13.0), "x", pos="above", size="footnotesize", gap=2)
    c.label((5.5, 13.0), "x^2 \\bmod 21", pos="above", size="footnotesize", gap=2)
