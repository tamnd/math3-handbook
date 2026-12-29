"""D9, Chapter 7, fig:kkln-derivative. The values of D_1 f for f = Maj_9 (left) and f = Tribes_{3,3} (right) at the
256 choices of x_2, ..., x_9, as two grids of 16 x 16 squares. A filled square has D_1 f = 1, an empty one 0.

The row of a square is given by x_2, ..., x_5 and the column by x_6, ..., x_9, with the bit 1 for the value -1. The
program computes D_1 f from the two values f(x^{1->1}) and f(x^{1->-1}), checks that no value is -1, and checks the
counts 70 and 49 of the filled squares.
"""

from mhb.figlib import figure, style


def maj9(x):  # x is a tuple of 9 signs
    return 1 if sum(x) > 0 else -1


def tribes33(x):
    return -1 if any(all(t == -1 for t in x[3 * k:3 * k + 3]) for k in range(3)) else 1


def deriv(f, rest):
    return (f((1,) + rest) - f((-1,) + rest)) // 2


def signs(m):  # the 8 signs x_2, ..., x_9 of the number m, bit j for x_{j+2}
    return tuple(-1 if (m >> j) & 1 else 1 for j in range(8))


GRIDS = []
for f in (maj9, tribes33):
    g = {}
    for m in range(256):
        d = deriv(f, signs(m))
        assert d in (0, 1)
        g[(m & 15, m >> 4)] = d
    GRIDS.append(g)
assert sum(GRIDS[0].values()) == 70 and sum(GRIDS[1].values()) == 49

STEP, SIDE, GAP = 0.25, 0.21, 5.0

ALT = ("Two square grids side by side, each of 16 rows and 16 columns of small squares. In the left grid, for the "
       "majority of 9 bits, 70 of the 256 squares are filled, spread in small blocks over the whole grid. In the right grid, "
       "for tribes with three tribes of three bits, 49 squares are filled, all in the rows where the two other "
       "bits of the first tribe are true. All other squares are empty.")


@figure("d9-kkln-derivative", size=(4.2, 2.3), aspect="auto", alt=ALT)
def derivative(c):
    for k, (g, name) in enumerate(zip(GRIDS, (r"D_1 \mathrm{Maj}_9", r"D_1 \mathrm{Tribes}_{3,3}"))):
        x0 = k * GAP
        for (r, col), d in g.items():
            x, y = x0 + col * STEP, (15 - r) * STEP
            pts = [(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)]
            if d:
                c.polygon(pts, fill="series1", color="series1", width=style.AXIS)
            else:
                c.polygon(pts, color="muted", width=style.AXIS)
        c.label((x0 + 8 * STEP, 16 * STEP + 0.05), name, pos="above", size="footnotesize")
