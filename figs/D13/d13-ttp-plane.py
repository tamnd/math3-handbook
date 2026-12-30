"""D13, Chapter 11, fig:ttp-plane. The plane of x and y for T(M; x, y). The dots (1, 1), (2, 1), (1, 2), (2, 2) count
bases, independent sets, spanning sets and all subsets; (2, 0) counts acyclic orientations; the axis y = 0 carries the
chromatic polynomial, the axis x = 0 the flow polynomial, and the hyperbola (x - 1)(y - 1) = 2 the weight enumerators
of binary codes. Checked below for K4 with T = x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3: the four counts are 16, 38,
38, 64 and T(2, 0) = 24."""

from mhb.figlib import figure


def T(x, y):
    return x ** 3 + 3 * x ** 2 + 2 * x + 4 * x * y + 2 * y + 3 * y ** 2 + y ** 3


assert [T(1, 1), T(2, 1), T(1, 2), T(2, 2), T(2, 0)] == [16, 38, 38, 64, 24]
DOTS = [((1, 1), "(1, 1)", "below left"), ((2, 1), "(2, 1)", "below right"), ((1, 2), "(1, 2)", "above left"),
        ((2, 2), "(2, 2)", "below right"), ((2, 0), "(2, 0)", "above right")]

ALT = ("The x, y plane from -1.5 to 3 in both directions. The x axis and the y axis are drawn thick in the accent "
       "color. Five dots: (1, 1), (2, 1), (1, 2) and (2, 2) form a unit square, and (2, 0) lies on the x axis. A "
       "hyperbola with the center (1, 1) has two branches: one through (2, 3) and (3, 2) at the upper right, the "
       "other through (0, -1) and (-1, 0) at the lower left.")


@figure("d13-ttp-plane", size=(3.0, 3.0), aspect="equal", alt=ALT)
def plane(c):
    c.axes(-1.5, 3.0, -1.5, 3.0, xticks=[-1, 1, 2], yticks=[-1, 1, 2], over=0.3)
    c.segment((-1.5, 0), (3.0, 0), color="accent", width=1.6)
    c.segment((0, -1.5), (0, 3.0), color="accent", width=1.6)
    right = [(1 + 2 / (y - 1), y) for y in [2 + 0.05 * k for k in range(21)]]
    left = [(x, 1 + 2 / (x - 1)) for x in [-1.5 + 0.0425 * k for k in range(41)]]
    c.curve(right, color="ink", width=1.0)
    c.curve(left, color="ink", width=1.0)
    for p, lab, pos in DOTS:
        c.point(p, label=lab, pos=pos, size="scriptsize", r=1.8, halo=True)
    c.label((2.75, 2.65), "(x - 1)(y - 1) = 2", pos="right", size="scriptsize")
