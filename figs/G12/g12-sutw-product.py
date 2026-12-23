"""G12, Chapter 6, fig:sutw-product.

The 12 weights of V_3 (x) V_2 in a rectangle, cut into three strings with the weights of V_5, V_3 and V_1.

The program checks that the strings are disjoint, cover the rectangle, and have the weights of the three parts.
"""

from mhb.figlib import FULL, figure

DOTS = {(3 - 2 * i, 2 - 2 * j) for i in range(4) for j in range(3)}
STRINGS = {5: [(3, 2), (1, 2), (-1, 2), (-3, 2), (-3, 0), (-3, -2)], 3: [(3, 0), (1, 0), (-1, 0), (-1, -2)],
           1: [(3, -2), (1, -2)]}
assert sorted(p for s in STRINGS.values() for p in s) == sorted(DOTS) and len(DOTS) == 12
for m, s in STRINGS.items():
    assert [x + y for x, y in s] == list(range(m, -m - 1, -2))
ALT = ("Four columns and three rows of dots with their sums as numbers. The first string goes along the top row and down the "
       "left column, the second one fits inside it, and the last one has two dots.")


@figure("g12-sutw-product", size=(0.75 * FULL, 2.6), alt=ALT)
def picture(c):
    for m, s in STRINGS.items():
        c.path(s, color="accent", width=1.4)
        c.label((s[0][0] + 0.75, s[0][1]), f"V_{m}", pos="right", gap=2, color="accent")
        for x, y in s:
            c.point((x, y), r=2.3)
            c.label((x, y), str(x + y), pos="above right", gap=3.2, size="footnotesize")
    for x in (-3, -1, 1, 3):
        c.label((x, -2.75), str(x), pos="below", gap=1, size="footnotesize")
    for y in (-2, 0, 2):
        c.label((-3.9, y), str(y), pos="left", gap=1, size="footnotesize")
    c.path([(-3.75, -2.7), (3.6, -2.7)], color="muted", width=0.5)
    c.path([(-3.75, -2.7), (-3.75, 2.6)], color="muted", width=0.5)
    c.label((3.6, -2.7), "3 - 2i", pos="right", gap=4, size="footnotesize")
    c.label((-3.75, 2.6), "2 - 2j", pos="above", gap=3, size="footnotesize")
