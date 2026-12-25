"""A10, Chapter 12, fig:dcat-extension. The extension Z/4 of Z/2 by Z/2 as a morphism of degree 1, and its roof.

The program checks that the squares of the lower part commute and that no homotopy makes the right arrow zero.
"""

from mhb.figlib import FULL, figure

assert all((2 * x) % 4 == 2 * (x % 2) for x in range(-4, 5))  # lambda d = i k
assert not any((2 * s) % 2 == 1 for s in range(2))

ALT = ("Above, a row with four objects: Z/2, Z/4, Z/2 and Z/2 shifted by 1, with arrows i, p and a colored arrow h. Below, "
       "three columns in the degrees 0 and minus 1. The middle column is Z in degree minus 1 with an arrow, 2, up to Z in "
       "degree 0. From Z in degree 0 an arrow, mod 2, leads left to Z/2. From Z in degree minus 1 a colored arrow, k equal "
       "to mod 2, leads right to Z/2. The other places are 0.")
ROW = (r"\mathbb{Z}/2", r"\mathbb{Z}/4", r"\mathbb{Z}/2", r"\mathbb{Z}/2[1]")


@figure("a10-dcat-extension", size=(FULL, 2.5), alt=ALT)
def extension(c):
    for k, t in enumerate(ROW):
        c.label((3 * k + 0.5, 2.9), t, pos="center")
    for k, t in enumerate("iph"):
        c.arrow((3 * k + 1.05, 2.9), (3 * k + 2.8 - 0.1 * (k == 2), 2.9), color="accent" if t == "h" else "ink", width=1.1)
        c.label((3 * k + 1.95, 2.9), t, pos="above", size="small", color="accent" if t == "h" else "ink")
    for n in (0, -1):
        y = 1.3 * (n + 1)
        c.label((-0.9, y), str(n), pos="center", color="muted", size="small")
        c.label((1.0, y), r"\mathbb{Z}/2" if n == 0 else "0", pos="center")
        c.label((5.0, y), r"\mathbb{Z}", pos="center")
        c.label((9.0, y), r"\mathbb{Z}/2" if n else "0", pos="center")
    c.arrow((5.0, 0.3), (5.0, 1.0), width=1.0)
    c.label((5.0, 0.65), "2", pos="right", size="small", gap=4)
    c.arrow((4.6, 1.3), (1.6, 1.3), width=1.1)
    c.label((3.1, 1.3), r"\varepsilon = \operatorname{mod} 2", pos="above", size="small")
    c.arrow((5.4, 0), (8.4, 0), color="accent", width=1.1)
    c.label((6.9, 0), r"k = \operatorname{mod} 2", pos="above", size="small", color="accent")
    for x, t in ((1.0, r"\mathbb{Z}/2"), (5.0, "P"), (9.0, r"\mathbb{Z}/2[1]")):
        c.label((x, -0.75), t, pos="center", size="small", color="muted")
