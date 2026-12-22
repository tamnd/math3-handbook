"""A7, Chapter 12, fig:flt-equational. A relation ax = 0 in M and its factorization x = By with aB = 0.

Left: the matrices as blocks, for n = 3 and q = 2. Right: the numbers a = (6, -4), x = (4, 6), B = (2, 3), y = 2 over
Z. The program checks the numbers and the fact behind the picture: every solution of 6 x_1 - 4 x_2 = 0 in a box is a
multiple of the column (2, 3).
"""

from mhb.figlib import WIDE, figure, tint

a, B, y = (6, -4), (2, 3), 2
x = tuple(b * y for b in B)
assert x == (4, 6)
assert sum(p * q for p, q in zip(a, x)) == 0 and sum(p * q for p, q in zip(a, B)) == 0
for u in range(-30, 31):
    for v in range(-30, 31):
        if a[0] * u + a[1] * v == 0:
            assert u % 2 == 0 and (u, v) == (B[0] * (u // 2), B[1] * (u // 2))

ALT = ("Two rows. The upper row shows blocks: a row a of three cells times a column x of three cells is 0; the column x "
       "equals the block B of three rows and two columns times a column y of two cells; and a times B is 0. The cells of a and B "
       "are tinted, those of x and y are white. The lower row shows the numbers: (6, -4) times the column (4, 6) is 0, "
       "the column (4, 6) is the column (2, 3) times 2, and (6, -4) times the column (2, 3) is 0.")

S = 0.36


def block(c, cx, cy, rows, cols, name, ring):
    w, h = cols * S, rows * S
    x0, y0 = cx - w / 2, cy - h / 2
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="ink", width=0.7,
              fill=tint("accent", 0.8) if ring else None)
    for i in range(1, rows):
        c.segment((x0, y0 + i * S), (x0 + w, y0 + i * S), color="muted", width=0.4)
    for j in range(1, cols):
        c.segment((x0 + j * S, y0), (x0 + j * S, y0 + h), color="muted", width=0.4)
    c.label((cx, y0 + h), name, pos="above", size="footnotesize")


@figure("a7-flt-equational", size=(WIDE * 0.9, 2.5), alt=ALT)
def equational(c):
    y0 = 2.0
    block(c, 0.6, y0, 1, 3, "a", True)
    block(c, 1.6, y0, 3, 1, "x", False)
    c.label((2.3, y0), "= 0", pos="center")
    block(c, 4.0, y0, 3, 1, "x", False)
    c.label((4.5, y0), "=", pos="center")
    block(c, 5.2, y0, 3, 2, "B", True)
    block(c, 5.95, y0, 2, 1, "y", False)
    block(c, 7.7, y0, 1, 3, "a", True)
    block(c, 8.8, y0, 3, 2, "B", True)
    c.label((9.65, y0), "= 0", pos="center")
    y1 = 0.45
    col = r"\begin{pmatrix} %d \\ %d \end{pmatrix}"
    c.label((1.4, y1), r"(6, -4)" + col % x + " = 0", pos="center", size="footnotesize", box=(2.4, 0.8))
    c.label((5.0, y1), col % x + " = " + col % B + r" \cdot 2", pos="center", size="footnotesize", box=(2.4, 0.8))
    c.label((8.6, y1), r"(6, -4)" + col % B + " = 0", pos="center", size="footnotesize", box=(2.4, 0.8))
