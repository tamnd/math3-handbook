"""T1, Chapter 3, fig:qres-circle-points. The solutions of x^2 + y^2 = 1 (mod 13).

A 13 by 13 grid of the pairs (x, y) with 0 <= x, y < 13. The twelve pairs with x^2 + y^2 = 1 (mod 13) are marked.
There are 13 - (-1/13) = 12 of them, as Section 3.6 predicts. The program counts them.
"""

from mhb.figlib import figure

P = 13
PTS = [(x, y) for x in range(P) for y in range(P) if (x * x + y * y) % P == 1]
assert len(PTS) == 12

ALT = ("A square grid of 13 by 13 small grey dots for x and y from 0 to 12. Twelve dots are large and blue: (0, 1), "
       "(0, 12), (1, 0), (12, 0) and eight more, placed symmetrically, the solutions of x squared plus y squared "
       "congruent to 1 modulo 13.")


@figure("t1-qres-circle-points", size=(2.6, 2.6), alt=ALT)
def grid(c):
    s = 0.16
    for x in range(P):
        for y in range(P):
            if (x, y) in PTS:
                c.point((x * s, y * s), color="series1", r=2.2)
            else:
                c.point((x * s, y * s), color="light", r=0.8)
    for v in (0, 4, 8, 12):
        c.label((v * s, -0.1), str(v), pos="below", size="scriptsize", color="muted")
        c.label((-0.1, v * s), str(v), pos="left", size="scriptsize", color="muted")
    c.text((6 * s, -0.42), r"$x$", pos="center", size="footnotesize")
    c.text((-0.45, 6 * s), r"$y$", pos="center", size="footnotesize")
