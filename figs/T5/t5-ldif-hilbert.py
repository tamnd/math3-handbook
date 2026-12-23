"""T5, Chapter 8, fig:ldif-hilbert. The orders of the ramification groups as columns.

The orders come from the numbers i_G(sigma): G_i has the elements with i_G >= i + 1. The area above the height 1 is the
sum of the numbers i_G.
"""

import math

from mhb.figlib import FULL, figure

NINE = [math.gcd(a - 1, 9) for a in range(2, 9) if a % 3]
CUBE = [1, 1, 1, 4, 4]


def orders(numbers):
    return [1 + sum(i >= u + 1 for i in numbers) for u in range(5)]


FIELDS = [(r"\mathbb{Q}_3(\zeta_9)", NINE), (r"\mathbb{Q}_3(\sqrt[3]{3}, \zeta_3)", CUBE)]
assert orders(NINE) == [6, 3, 3, 1, 1] and orders(CUBE) == [6, 3, 3, 3, 1]
for (_, numbers), area in zip(FIELDS, (9, 11)):
    assert sum(g - 1 for g in orders(numbers)) == sum(numbers) == area

ALT = ("Two bar charts of the orders of the groups G_i for i from 0 to 4. The left one has the heights 6, 3, 3, 1, 1. "
       "The right one has the heights 6, 3, 3, 3, 1. The parts above the height 1 are shaded.")


@figure("t5-ldif-hilbert", size=(FULL, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 13.2, -1.1, 7.6)
    for k, (name, numbers) in enumerate(FIELDS):
        x0 = 7.2 * k
        for i, g in enumerate(orders(numbers)):
            x = x0 + i
            c.region([(x, 0), (x + 1, 0), (x + 1, 1), (x, 1)], color="muted", edge="muted", width=0.6)
            if g > 1:
                c.region([(x, 1), (x + 1, 1), (x + 1, g), (x, g)], color="accent", edge="accent", width=0.9)
                c.label((x + 0.5, (g + 1) / 2), str(g - 1), pos="center", size="footnotesize", gap=0)
            c.label((x + 0.5, -0.6), str(i), pos="center", size="scriptsize", color="muted", gap=0)
        c.arrow((x0, 0), (x0 + 5.5, 0), color="ink", width=0.7)
        c.arrow((x0, 0), (x0, 7.0), color="ink", width=0.7)
        c.segment((x0, 1), (x0 + 5.3, 1), color="ink", width=1.0)
        c.label((x0 + 5.6, -0.6), "i", pos="center", size="footnotesize", gap=0)
        for y in (1, 3, 6):
            c.tick((x0, y), direction=(1, 0))
            c.label((x0 - 0.2, y), str(y), pos="left", size="scriptsize", color="muted", gap=0)
        c.label((x0 + 3.2, 6.3), name, pos="center", size="footnotesize", gap=0)
