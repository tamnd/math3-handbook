"""A6, Chapter 6, fig:hadj-left-exact. The sequence 0 -> Z -> Z -> Z/2 -> 0 after Hom(Z/2, -) and after Hom(-, Z).

Top: Hom(Z/2, -) gives 0 -> 0 -> 0 -> Z/2 -> 0, and the last map 0 -> Z/2 is not onto. Bottom: Hom(-, Z) reverses
the arrows and gives 0 -> 0 -> Z -> Z -> 0, the map Z -> Z multiplication by 2, which is not onto. The program counts
the homomorphisms of each group by brute force on small models: Hom(Z/2, Z/2) has 2 elements, Hom(Z/2, Z) is 0 since
no nonzero integer y has 2y = 0, and multiplication by 2 misses the odd integers.
"""

from mhb.figlib import FULL, figure

assert [y for y in range(-50, 51) if 2 * y == 0] == [0]                  # Hom(Z/2, Z) = 0
assert len([y for y in range(2) if (2 * y) % 2 == 0]) == 2               # Hom(Z/2, Z/2) = Z/2
assert sorted({2 * k for k in range(-5, 6)} ^ set(range(-10, 11)))[:3] == [-9, -7, -5]  # 2Z misses the odd ones

ALT = ("Two rows of groups joined by arrows. Top, labelled Hom of Z mod 2 and minus: 0, 0, 0, Z mod 2, 0. The arrow "
       "from 0 into Z mod 2 is in the accent colour and marked not onto. Bottom, labelled Hom of minus and Z: 0, 0, "
       "Z, Z, 0. The arrow from Z to Z is labelled times 2, and it is in the accent colour and marked: it misses "
       "the odd numbers, so it is not onto.")

XS = [0.0, 1.1, 2.2, 3.5, 4.8]


def row(c, y, groups, maps, bad, note):
    for x, g in zip(XS, groups):
        c.label((x, y), g, pos="center", color="ink")
    for i in range(len(XS) - 1):
        colour = "accent" if i == bad else "ink"
        c.arrow((XS[i] + 0.3, y), (XS[i + 1] - 0.3, y), width=0.7, color=colour,
                label=maps[i] or None, pos="above", at=0.5)
    c.label(((XS[bad] + XS[bad + 1]) / 2, y - 0.35), note, pos="center", size="scriptsize", color="accent",
            math=False)


@figure("a6-hadj-left-exact", size=(FULL, 1.6), alt=ALT)
def left_exact(c):
    c.label((-0.5, 1.4), r"\operatorname{Hom}(\mathbb{Z}/2, -)", pos="left", size="footnotesize")
    row(c, 1.4, ["0", "0", "0", r"\mathbb{Z}/2", "0"], ["", "", "", ""], 2, "not onto")
    c.label((-0.5, 0.0), r"\operatorname{Hom}(-, \mathbb{Z})", pos="left", size="footnotesize")
    row(c, 0.0, ["0", "0", r"\mathbb{Z}", r"\mathbb{Z}", "0"], ["", "", r"\cdot 2", ""], 2, "misses the odd numbers")
