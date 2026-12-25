"""T5, Chapter 3, fig:lhen-smooth. Zeros of y^2 = x^3 + x + 1 modulo 5, and the zeros modulo 25 over (0, 1).

The program counts the zeros modulo 5, 25 and 125 and checks the line 2t = s for the lifts (5s, 1 + 5t).
"""

from mhb.figlib import FULL, figure


def f(x, y):
    return y * y - x ** 3 - x - 1


ZEROS = [(x, y) for x in range(5) for y in range(5) if f(x, y) % 5 == 0]
assert ZEROS == [(0, 1), (0, 4), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2), (4, 3)]
for q, n in ((25, 40), (125, 200)):
    assert sum(f(x, y) % q == 0 for x in range(q) for y in range(q)) == n
LIFTS = [(s, t) for s in range(5) for t in range(5) if f(5 * s, 1 + 5 * t) % 25 == 0]
assert LIFTS == [(s, t) for s in range(5) for t in range(5) if (2 * t - s) % 5 == 0] and len(LIFTS) == 5

ALT = ("Two square grids of 25 points. In the left one, x and y run from 0 to 4 modulo 5, and the filled points are "
       "(0, 1), (0, 4), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2) and (4, 3). The point (0, 1) has a ring, and an arrow "
       "leads from it to the right grid. In the right one, x is 0, 5, 10, 15, 20 and y is 1, 6, 11, 16, 21, and the "
       "filled points are (0, 1), (5, 16), (10, 6), (15, 21) and (20, 11).")


@figure("t5-lhen-smooth", size=(FULL, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.3, 12.6, -1.0, 5.1)
    for x0, good, xs, ys, name in ((0.0, ZEROS, range(5), range(5), "mod 5"),
                                   (7.6, LIFTS, range(0, 25, 5), range(1, 26, 5), "mod 25")):
        for i in range(5):
            c.segment((x0 + i, 0), (x0 + i, 4), color="light", width=0.5)
            c.segment((x0, i), (x0 + 4, i), color="light", width=0.5)
            c.label((x0 + i, -0.2), str(xs[i]), pos="below", size="scriptsize", color="muted")
            c.label((x0 - 0.2, i), str(ys[i]), pos="left", size="scriptsize", color="muted")
        for i in range(5):
            for j in range(5):
                if (i, j) in good:
                    c.point((x0 + i, j), color="accent", r=3.2)
                else:
                    c.point((x0 + i, j), color="muted", r=1.0)
        c.text((x0 + 2, 4.75), name, pos="center", size="footnotesize")
    c.circle((0, 1), 0.22, color="ink", width=1.0)
    c.segment((0.32, 1.05), (6.55, 2.0), color="ink", width=0.9, arrow="->")
