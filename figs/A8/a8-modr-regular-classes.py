"""A8, Chapter 11, fig:modr-regular-classes. The classes of S_4, shaded when they are p-regular, for p = 2 and 3.

The program lists the 24 permutations of {0, 1, 2, 3}, sorts them into classes by cycle type, and checks the class
sizes 1, 6, 3, 8, 6 and the element orders 1, 2, 2, 3, 4. A class is p-regular when p does not divide the order:
two classes for p = 2 and four for p = 3, the numbers of simple modules of thm:modr-number-simples.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint


def cycle_type(g):
    seen, out = set(), []
    for i in range(4):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = g[j]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


SIZES = {}
for g in itertools.permutations(range(4)):
    t = cycle_type(g)
    SIZES[t] = SIZES.get(t, 0) + 1
CLASSES = [((1, 1, 1, 1), "1"), ((2, 1, 1), "(1\\,2)"), ((2, 2), "(1\\,2)(3\\,4)"), ((3, 1), "(1\\,2\\,3)"),
           ((4,), "(1\\,2\\,3\\,4)")]
assert [SIZES[t] for t, _ in CLASSES] == [1, 6, 3, 8, 6]
ORDERS = [math.lcm(*t) for t, _ in CLASSES]
assert ORDERS == [1, 2, 2, 3, 4]
REG = {p: [o % p != 0 for o in ORDERS] for p in (2, 3)}
assert sum(REG[2]) == 2 and sum(REG[3]) == 4

ALT = ("A table with five columns, one for each class of S_4: 1, (1 2), (1 2)(3 4), (1 2 3) and (1 2 3 4), with "
       "the sizes 1, 6, 3, 8, 6 and the orders 1, 2, 2, 3, 4 below. Two rows follow, for p = 2 and p = 3. For p = 2 "
       "the cells of 1 and (1 2 3) are shaded. For p = 3 all cells but (1 2 3) are shaded.")


@figure("a8-modr-regular-classes", size=(FULL, 1.8), alt=ALT)
def regular(c):
    c.view(-0.2, 13.2, -0.3, 4.1)
    w, h, x0 = 2.1, 0.8, 2.4
    c.text((1.1, 3.55), "class", size="footnotesize")
    c.text((1.1, 2.85), "size, order", size="footnotesize")
    for i, ((t, name), o) in enumerate(zip(CLASSES, ORDERS)):
        x = x0 + i * w
        c.label((x + w / 2, 3.55), name, pos="center", size="footnotesize")
        c.label((x + w / 2, 2.85), f"{SIZES[t]},\\ {o}", pos="center", size="footnotesize")
    for r, (p, col) in enumerate([(2, "series1"), (3, "series2")]):
        y = 1.4 - r * (h + 0.25)
        c.label((1.1, y + h / 2), f"p = {p}", pos="center", size="footnotesize")
        for i, reg in enumerate(REG[p]):
            x = x0 + i * w
            c.rounded_rect(x + 0.08, y, x + w - 0.08, y + h, 0.1, color=col if reg else "light", width=0.6,
                           fill=tint(col, 0.75) if reg else None)
            c.text((x + w / 2, y + h / 2), "regular" if reg else "", size="scriptsize")
