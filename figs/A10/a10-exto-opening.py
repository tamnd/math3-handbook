"""A10, Chapter 5, fig:exto-opening. The two losses for 0 -> Z -6-> Z -> Z/6 -> 0 and the group Z/4.

The program finds the kernel of 6 on Z/4 and all homomorphisms Z/4 -> Z/6 by a search.
"""

from mhb.figlib import FULL, figure

TIMES = {x: 6 * x % 4 for x in range(4)}
KERNEL = {x for x, y in TIMES.items() if y == 0}
assert KERNEL == {0, 2}
HOMS = [a for a in range(6) if 4 * a % 6 == 0]          # the images of 1
assert HOMS == [0, 3] and len(HOMS) == len(KERNEL)
assert [y for y in range(-50, 51) if 4 * y == 0] == [0]

ALT = ("Two pictures. Left: two columns with the elements 0, 1, 2, 3 of Z/4. Colored arrows go from 0 and from 2 to "
       "0. Black arrows go from 1 and from 3 to 2. Right: a triangle. The map g goes from Z/4 to Z/6 and sends 1 to "
       "3. The projection goes from Z down to Z/6. A dashed colored arrow from Z/4 up to Z has a question mark.")


@figure("a10-exto-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    w, h = 2.0, 0.62
    for x in range(4):
        c.point((0, x * h), str(x), pos="left", color="accent" if x in KERNEL else "ink")
        c.point((w, x * h), str(x), pos="right")
    for x, y in TIMES.items():
        dy = (y - x) * h
        c.arrow((0.06 * w, x * h + 0.06 * dy), (0.94 * w, x * h + 0.94 * dy), width=0.9,
                color="accent" if x in KERNEL else "ink")
    c.label((0, 3 * h + 0.42), r"\mathbb{Z}/4", pos="center")
    c.label((w, 3 * h + 0.42), r"\mathbb{Z}/4", pos="center")
    c.label((w / 2, 3 * h + 0.42), "6", pos="center")
    a, b, z = (3.6, 0.3), (6.0, 0.3), (6.0, 1.9)
    c.label(a, r"\mathbb{Z}/4", pos="center")
    c.label(b, r"\mathbb{Z}/6", pos="center")
    c.label(z, r"\mathbb{Z}", pos="center")
    c.arrow((4.0, 0.3), (5.6, 0.3), width=0.9)
    c.arrow((6.0, 1.68), (6.0, 0.52), width=0.9)
    c.arrow((3.87, 0.48), (5.8, 1.77), color="accent", width=0.9, dash="dashed")
    c.label((4.8, 0.22), r"g\colon 1 \mapsto 3", pos="below")
    c.label((4.75, 1.2), "?", pos="above left", color="accent")
