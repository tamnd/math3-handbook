"""T1, Chapter 12, fig:oly-cubes-mod-9. The cubes modulo 7 and modulo 9.

Each panel has the residues x on the top row and the residues on the bottom row, with an arrow from x to x^3. The
units modulo 7 and modulo 9 form cyclic groups of order 6, which 3 divides, so the cubes of the units are only the
two residues of order dividing 2, namely 1 and -1. With 0 (and, modulo 9, the multiples of 3, whose cubes are 0) the
cubes take only the three values 0, 1 and -1. The program checks this.
"""

from mhb.figlib import FULL, figure

CUBES = {n: {x: x ** 3 % n for x in range(n)} for n in (7, 9)}
assert set(CUBES[7].values()) == {0, 1, 6} and set(CUBES[9].values()) == {0, 1, 8}

ALT = ("Two panels. Left, modulo 7: a top row 0 to 6 and a bottom row 0 to 6, with an arrow from each x to x cubed "
       "mod 7; the arrows land only on 0, 1 and 6. Right, modulo 9: rows 0 to 8, arrows from x to x cubed mod 9, "
       "landing only on 0, 1 and 8.")

COL = {0: "muted", 1: "series1"}


@figure("t1-oly-cubes-mod-9", size=(FULL, 1.6), alt=ALT)
def plot(c):
    top, bot, dx = 1.5, 0.0, 0.55
    for n, x0 in ((7, 0.0), (9, 4.6)):
        c.text((x0 + (n - 1) * dx / 2, top + 0.55), rf"modulo ${n}$", pos="center", size="footnotesize")
        for x in range(n):
            y = CUBES[n][x]
            col = COL.get(y, "series2")
            c.arrow((x0 + x * dx, top - 0.1), (x0 + y * dx, bot + 0.12), color=col, width=0.6)
        for k in range(n):
            c.point((x0 + k * dx, top), color="ink")
            c.label((x0 + k * dx, top), str(k), pos="above", size="footnotesize")
            hit = k in CUBES[n].values()
            c.point((x0 + k * dx, bot), color=COL.get(k, "series2") if hit else "light")
            c.label((x0 + k * dx, bot), str(k), pos="below", size="footnotesize")
    c.text((-0.55, top), r"$x$", pos="center", size="footnotesize")
    c.text((-0.55, bot), r"$x^3$", pos="center", size="footnotesize")
