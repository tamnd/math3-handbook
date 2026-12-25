"""A10, Chapter 6, fig:grco-profinite. The groups Z/2, Z/4, Z/8 as rings, and a function on Z/4 pulled back to Z/8.

The program checks that the function does not come from Z/2 and that the pullback has two points over each point.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

on4 = {0, 1}
on8 = {x for x in range(8) if x % 4 in on4}
assert on8 == {0, 1, 4, 5}
assert not any(on4 == {x for x in range(4) if x % 2 in s} for s in ({0}, {1}, {0, 1}, set()))

ALT = ("Three rings of dots from left to right, with 2, 4 and 8 dots, for the integers modulo 2, 4 and 8. Arrows lead "
       "from the ring of 8 to the ring of 4 and from there to the ring of 2, and dots on the right continue the row. "
       "On the ring of 4 the dots 0 and 1 are colored, and on the ring of 8 the dots 0, 1, 4 and 5.")


@figure("a10-grco-profinite", size=(FULL, 2.2), alt=ALT)
def profinite(c):
    for ox, m, R, on in ((0.0, 2, 0.8, set()), (3.9, 4, 1.15, on4), (8.6, 8, 1.6, on8)):
        c.circle((ox, 0), R, color="light", width=0.8)
        for x in range(m):
            a = 90 - 360 * x / m
            c.point((ox + R * cos(a * pi / 180), R * sin(a * pi / 180)), str(x), pos=a, r=2.6 if x in on else 2.0,
                    color="accent" if x in on else "ink", lcolor="ink", size="footnotesize")
        c.label((ox, 0), rf"\mathbb{{Z}}/{m}", pos="center")
    c.arrow((2.1, 0), (1.3, 0), color="ink", width=0.8)
    c.arrow((6.35, 0), (5.55, 0), color="ink", width=0.8)
    c.arrow((11.6, 0), (10.8, 0), color="ink", width=0.8)
    c.label((12.0, 0), r"\cdots", pos="center")
