"""D14, Chapter 9, fig:barr-extension. Two polynomials over F_5 that are 1 at the word 01.

The program computes both polynomials and checks the values of the text.
"""

from math import cos, pi, sin

from mhb.figlib import figure, tint

ASKED = [(3, 3), (2, 4), (0, 3)]
RING = [(cos(pi * k / 20), sin(pi * k / 20)) for k in range(41)]


def q(x, y):
    return (1 + 2 * x + 3 * y + x * y) % 5


def delta(x, y):
    return (1 - x) * y % 5


def r(x, y):
    return 4 * q(x, y) * delta(x, y) % 5


assert all(q(*a) == 0 for a in ASKED) and [q(0, 0), q(0, 1), q(1, 0), q(1, 1)] == [1, 4, 3, 2]
for g in (delta, r):
    assert [g(0, 0), g(0, 1), g(1, 0), g(1, 1)] == [0, 1, 0, 0]
assert all(r(*a) == 0 for a in ASKED) and any(delta(*a) != 0 for a in ASKED)


def words(g):
    return "; ".join("row " + str(y) + ": " + " ".join(str(g(x, y)) for x in range(5)) for y in range(5))


ALT = (f"Two grids with five rows and five columns, with x1 to the right and x2 upwards. Each cell has a value, and larger values are darker. Left, degree 1, from the bottom: {words(delta)}. "
       f"Right, degree 2, from the bottom: {words(r)}. In both grids the four cells at the lower left are framed, and circles are at (3, 3), (2, 4) and (0, 3).")


@figure("d14-barr-extension", size=(4.8, 2.35), alt=ALT)
def draw(c):
    for x0, title, g in ((0, r"\delta_{01}", delta), (7, "r", r)):
        c.label((x0 + 2.5, 5.4), title, pos="center", size="small")
        for x in range(5):
            c.label((x0 + x + 0.5, -0.35), str(x), pos="center", size="footnotesize")
            c.label((x0 - 0.3, x + 0.5), str(x), pos="center", size="footnotesize")
            for y in range(5):
                v = g(x, y)
                c.polygon([(x0 + x, y), (x0 + x + 1, y), (x0 + x + 1, y + 1), (x0 + x, y + 1)], color="muted",
                          fill="white" if v == 0 else tint("accent", 0.95 - 0.15 * v))
        for x, y in ASKED:
            c.polyline([(x0 + x + 0.5 + 0.38 * cx, y + 0.5 + 0.38 * cy) for cx, cy in RING], width=1.0)
        for x in range(5):
            for y in range(5):
                c.label((x0 + x + 0.5, y + 0.5), str(g(x, y)), pos="center", size="small")
        c.polygon([(x0, 0), (x0 + 2, 0), (x0 + 2, 2), (x0, 2)], color="ink", width=1.6)
        c.label((x0 + 5.35, -0.35), "x_1", pos="center", size="footnotesize")
        c.label((x0 - 0.3, 5.35), "x_2", pos="center", size="footnotesize")
    c.view(-0.7, 12.7, -0.7, 5.8)
