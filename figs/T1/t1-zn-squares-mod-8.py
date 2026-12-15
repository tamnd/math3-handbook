"""T1, Chapter 1, fig:zn-squares-mod-8. The squares modulo 7 and modulo 8.

Each panel has the residues x on the top row and the residues on the bottom row, with an arrow from x to x^2. The
arrows into 1 are blue. Modulo the prime 7 there are two of them, from 1 and 6, as Lagrange's theorem allows for a
polynomial of degree 2. Modulo 8 there are four, from 1, 3, 5 and 7. The program checks both counts.
"""

from mhb.figlib import FULL, figure

ROOTS = {n: [x for x in range(n) if x * x % n == 1] for n in (7, 8)}
assert ROOTS[7] == [1, 6] and ROOTS[8] == [1, 3, 5, 7]

ALT = ("Two panels. Left, modulo 7: a top row 0 to 6 and a bottom row 0 to 6, with an arrow from each x to x squared "
       "mod 7; the arrows from 1 and 6 to 1 are blue. Right, modulo 8: rows 0 to 7, arrows from x to x squared mod "
       "8; the four arrows from 1, 3, 5 and 7 to 1 are blue.")


@figure("t1-zn-squares-mod-8", size=(FULL, 1.6), alt=ALT)
def squares(c):
    top, bot, dx = 1.5, 0.0, 0.62
    for n, x0 in ((7, 0.0), (8, 5.6)):
        c.text((x0 + (n - 1) * dx / 2, top + 0.55), rf"modulo ${n}$", pos="center", size="footnotesize")
        for x in range(n):
            blue = x in ROOTS[n]
            c.arrow((x0 + x * dx, top - 0.1), (x0 + (x * x % n) * dx, bot + 0.12),
                    color="series1" if blue else "muted", width=0.9 if blue else 0.5)
        for k in range(n):
            c.point((x0 + k * dx, top), color="series1" if k in ROOTS[n] else "ink")
            c.label((x0 + k * dx, top), str(k), pos="above", size="footnotesize")
            c.point((x0 + k * dx, bot), color="series1" if k == 1 else "ink")
            c.label((x0 + k * dx, bot), str(k), pos="below", size="footnotesize")
    c.text((-0.55, top), r"$x$", pos="center", size="footnotesize")
    c.text((-0.55, bot), r"$x^2$", pos="center", size="footnotesize")
