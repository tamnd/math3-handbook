"""D15, Chapter 4, fig:fing-freivalds. Two ways to check AB = C for n x n matrices.

Above, the product AB costs n^3 multiplications. Below, the test of Freivalds computes Br, then A(Br), and Cr, each
with n^2 multiplications, and compares two vectors. The program checks that 3 n^2 < n^3 for n >= 4, and the counts
3 * 10^6 and 10^9 of the text for n = 1000.
"""

from mhb.figlib import FULL, figure, style

assert all(3 * n * n < n**3 for n in range(4, 200))
assert (3 * 1000**2, 1000**3) == (3 * 10**6, 10**9)

ALT = ("Two rows of boxes joined by arrows. The upper row: the boxes A and B lead to a box A B, marked n cubed "
       "multiplications, which leads to a comparison with C. The lower row: a box r leads to B r, then to A of B r, "
       "and r also leads to C r; each of these three steps is marked n squared. The two vectors A of B r and C r "
       "lead to a comparison of two vectors.")


def box(c, x, y, text, w=1.1):
    c.rounded_rect(x - w / 2, y - 0.3, x + w / 2, y + 0.3, 0.1, color="ink", width=style.VECTOR)
    c.label((x, y), text, pos="center", size="footnotesize")


@figure("d15-fing-freivalds", size=(FULL, 2.0), aspect="equal", alt=ALT)
def draw(c):
    y = 2.6
    box(c, 0.6, y, "A, B")
    box(c, 3.2, y, "AB")
    box(c, 6.4, y, "AB = C\\,?", w=1.5)
    c.arrow((1.15, y), (2.65, y), color="series2")
    c.label((1.9, y), r"n^3", pos="above", size="scriptsize", gap=3)
    c.arrow((3.75, y), (5.65, y), color="series2")
    y0, y1 = 1.0, 0.0
    box(c, 0.6, 0.5, "r")
    box(c, 2.2, y0, "Br")
    box(c, 4.0, y0, "A(Br)")
    box(c, 3.1, y1, "Cr")
    box(c, 6.4, 0.5, "A(Br) = Cr\\,?", w=1.9)
    c.arrow((1.15, 0.6), (1.65, y0), color="series1")
    c.arrow((2.75, y0), (3.45, y0), color="series1")
    c.label((3.1, y0), r"n^2", pos="above", size="scriptsize", gap=3)
    c.label((1.4, 0.8), r"n^2", pos="above left", size="scriptsize", gap=2)
    c.arrow((1.15, 0.4), (2.55, y1), color="series1")
    c.label((1.85, 0.2), r"n^2", pos="below left", size="scriptsize", gap=2)
    c.arrow((4.55, y0), (5.45, 0.6), color="ink")
    c.arrow((3.65, y1), (5.45, 0.4), color="ink")
