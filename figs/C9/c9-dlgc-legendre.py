"""C9, Chapter 6, fig:dlgc-legendre. The Legendre symbols of g^a, g^b and g^ab modulo 2039 for the primitive root 7.

The program computes the symbols by Euler's criterion. It asserts that 7 has order 2038, that the symbol of 7^e is
(-1)^e for every e, so that the symbols of the three elements depend only on the parities of a and b. It asserts
that exactly half of the elements 7^c have symbol +1, so that in the random world the third symbol is +1 with
probability 1/2. The row of the example a = 123, b = 456 is marked.
"""

from mhb.figlib import figure, style, tint

P, R = 2039, 7


def leg(x):
    r = pow(x, (P - 1) // 2, P)
    return -1 if r == P - 1 else r


assert all(pow(R, (P - 1) // d, P) != 1 for d in (2, 1019))
assert all(leg(pow(R, e, P)) == (-1) ** e for e in range(P - 1))
assert sum(leg(pow(R, c, P)) == 1 for c in range(P - 1)) == (P - 1) // 2
assert [leg(pow(R, e, P)) for e in (123, 456, 123 * 456)] == [-1, 1, 1]

ROWS = [(0, 0), (0, 1), (1, 0), (1, 1)]
TABLE = [[(-1) ** a, (-1) ** b, (-1) ** (a * b)] for a, b in ROWS]
for (a, b), row in zip(ROWS, TABLE):
    assert row[2] == (-1 if row[0] == row[1] == -1 else 1)

ALT = ("A table with four rows, one for each pair of parities of a and b, and four columns: the symbols of g to the "
       "a, of g to the b, of g to the ab, and of a uniform element. The first three columns hold plus 1 or minus 1; "
       "the third column is minus 1 only in the row where a and b are both odd. The last column holds plus or minus "
       "1 with probability one half in each row. The row a odd, b even, of the example is marked.")

HEAD = [r"\bigl(\tfrac{g^a}{p}\bigr)", r"\bigl(\tfrac{g^b}{p}\bigr)", r"\bigl(\tfrac{g^{ab}}{p}\bigr)",
        r"\bigl(\tfrac{g^{c}}{p}\bigr)"]


@figure("c9-dlgc-legendre", size=(4.6, 2.2), aspect="auto", alt=ALT)
def legendre(c):
    c.view(-3.3, 8.2, -0.3, 5.6)
    for j, h in enumerate(HEAD):
        c.label((j * 2 + 1, 4.75), h, pos="center", size="footnotesize")
    for i, ((a, b), row) in enumerate(zip(ROWS, TABLE)):
        y = 3 - i
        pa = r"a \text{ even}" if a == 0 else r"a \text{ odd}"
        pb = r"b \text{ even}" if b == 0 else r"b \text{ odd}"
        words = pa + r",\ " + pb
        c.label((-1.65, y + 0.5), words, pos="center", size="footnotesize",
                color="accent" if (a, b) == (1, 0) else "ink")
        for j, v in enumerate(row):
            fill = tint("accent", 0.6) if v < 0 else "white"
            c.polygon([(2 * j, y), (2 * j + 2, y), (2 * j + 2, y + 1), (2 * j, y + 1)], fill=fill, color="muted",
                      width=style.CONSTR)
            c.label((2 * j + 1, y + 0.5), "+1" if v > 0 else "-1", pos="center", size="footnotesize")
        c.polygon([(6, y), (8, y), (8, y + 1), (6, y + 1)], fill=tint("accent", 0.85), color="muted",
                  width=style.CONSTR)
        c.label((7, y + 0.5), r"\pm 1", pos="center", size="footnotesize")
    c.polygon([(-3.2, 2), (8, 2), (8, 1), (-3.2, 1)], color="accent", width=style.VECTOR)
