"""D5, Chapter 13, fig:ldec-folded. A Reed-Solomon codeword of length 16 over F_17, folded with m = 4.

The upper row shows the values of f at the powers of the primitive element 3, and the lower part the same values as four
columns. The program checks that 3 is primitive modulo 17. The four cells at the positions 4 to 7
stand for errors.
"""

from mhb.figlib import FULL, figure, tint

X = [pow(3, j, 17) for j in range(16)]
assert len(set(X)) == 16
BAD = range(4, 8)

ALT = ("A row of 16 cells with the positions 0 to 15. The cells 4 to 7 are shaded. An arrow leads down to four columns of "
       "four cells. The first column has the positions 0 to 3 from top to bottom, and the second column, which is shaded, "
       "4 to 7. The others have 8 to 11 and 12 to 15.")


@figure("d5-ldec-folded", size=(FULL * 0.8, 2.9), aspect="equal", alt=ALT)
def draw(c):
    def cell(x, y, j):
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", 0.6) if j in BAD else "white",
                  color="ink", width=0.7)
        c.label((x + 0.5, y + 0.5), str(j), pos="center", size="scriptsize")

    for j in range(16):
        cell(j, 6.2, j)
    for j in range(16):
        k, i = divmod(j, 4)
        cell(4 + 2.2 * k, 3 - i, j)
    c.arrow((7.8, 5.9), (7.8, 4.5), color="ink", width=1.0)
    c.text((8.2, 5.2), "fold, $m = 4$", pos="right", size="footnotesize")
    c.text((0, 7.9), r"the values $f(\gamma^j)$ for $j = 0, \dots, 15$", pos="right", size="footnotesize")
    c.text((3.6, 2), "4 letters", pos="left", size="footnotesize")
