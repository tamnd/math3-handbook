"""T5, Chapter 3, fig:lhen-node. Zeros modulo 25 over the singular zero (0, 0) modulo 5 of two cubic equations.

The program checks that y^2 = x^3 + x^2 and y^2 = x^3 + x^2 + 5 have the same zeros modulo 5, the numbers of zeros over
(0, 0) modulo 25 and 125, and that (0, 0) is their only singular zero.
"""

from mhb.figlib import FULL, figure


def f(x, y, c):
    return y * y - x ** 3 - x * x - c


Z = [[(x, y) for x in range(5) for y in range(5) if f(x, y, c) % 5 == 0] for c in (0, 5)]
assert Z[0] == Z[1] == [(0, 0), (3, 1), (3, 4), (4, 0)]
assert [p for p in Z[0] if 2 * p[1] % 5 == 0 and (3 * p[0] ** 2 + 2 * p[0]) % 5 == 0] == [(0, 0)]
OVER = [[(s, t) for s in range(5) for t in range(5) if f(5 * s, 5 * t, c) % 25 == 0] for c in (0, 5)]
assert [len(o) for o in OVER] == [25, 0]
assert sum(f(x, y, 0) % 125 == 0 for x in range(0, 125, 5) for y in range(0, 125, 5)) == 225
assert not any(f(x, y, 5) % 125 == 0 for x in range(0, 125, 5) for y in range(0, 125, 5))

ALT = ("Two square grids of the 25 points modulo 25 with x and y equal to 0, 5, 10, 15 or 20. For the equation "
       "y^2 = x^3 + x^2 all points are filled. For y^2 = x^3 + x^2 + 5 no point is filled.")


@figure("t5-lhen-node", size=(FULL, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.3, 12.6, -1.0, 5.1)
    names = (r"y^2 = x^3 + x^2", r"y^2 = x^3 + x^2 + 5")
    for x0, good, name in zip((0.0, 7.6), OVER, names):
        for i in range(5):
            c.segment((x0 + i, 0), (x0 + i, 4), color="light", width=0.5)
            c.segment((x0, i), (x0 + 4, i), color="light", width=0.5)
            c.label((x0 + i, -0.2), str(5 * i), pos="below", size="scriptsize", color="muted")
            c.label((x0 - 0.2, i), str(5 * i), pos="left", size="scriptsize", color="muted")
        for i in range(5):
            for j in range(5):
                if (i, j) in good:
                    c.point((x0 + i, j), color="accent", r=3.2)
                else:
                    c.point((x0 + i, j), color="muted", r=1.0)
        c.label((x0 + 2, 4.75), name, pos="center", size="footnotesize")
