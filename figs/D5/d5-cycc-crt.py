"""D5, Chapter 6, fig:cycc-crt. The ring R_7 over F_2 as a product of three fields, with idempotents.

The program computes the remainders of the words modulo the three factors of x^7 - 1 and checks the table.
"""

from mhb.figlib import FULL, figure


def rem(a, g):
    while a.bit_length() >= g.bit_length():
        a ^= g << (a.bit_length() - g.bit_length())
    return a


FACTORS = (0b11, 0b1011, 0b1101)
ROWS = [
    (r"\theta_0", r"1+x+\cdots+x^6", 0b1111111, (1, 0, 0)),
    (r"\theta_1", "1+x+x^2+x^4", 0b0010111, (0, 1, 0)),
    (r"\theta_3", "1+x^3+x^5+x^6", 0b1101001, (0, 0, 1)),
    (r"e=\theta_0+\theta_3", "x+x^2+x^4", 0b0010110, (1, 0, 1)),
]
for _, _, w, comp in ROWS:
    assert tuple(rem(w, f) for f in FACTORS) == comp
assert ROWS[0][2] ^ ROWS[2][2] == ROWS[3][2]

ALT = ("A table with four rows of words and three columns for the fields F 2, F 8 and F 8, which belong to the factors "
       "1 + x, 1 + x + x^3 and 1 + x^2 + x^3. The word 1 + x + ... + x^6 has the components 1, 0, 0. The word "
       "1 + x + x^2 + x^4 has 0, 1, 0. The word 1 + x^3 + x^5 + x^6 has 0, 0, 1. The sum of the first and the third, "
       "x + x^2 + x^4, has 1, 0, 1. Cells with 1 are shaded.")


@figure("d5-cycc-crt", size=(FULL * 0.95, 2.6), alt=ALT)
def draw(c):
    x0, cw, rh = 3.6, 1.5, 0.52
    heads = [(r"\mathbb{F}_2", "1+x"), (r"\mathbb{F}_8", "1+x+x^3"), (r"\mathbb{F}_8", "1+x^2+x^3")]
    for j, (a, b) in enumerate(heads):
        x = x0 + (j + 0.5) * cw
        c.label((x, 0.62), a, pos="center", size="footnotesize", gap=0)
        c.label((x, 0.27), b, pos="center", size="scriptsize", gap=0, color="muted")
    for i, (name, word, _, comp) in enumerate(ROWS):
        y = -i * rh - (0.2 if i == 3 else 0)
        c.label((0.65, y - rh / 2), name, pos="center", size="footnotesize", gap=0)
        c.label((2.45, y - rh / 2), word, pos="center", size="footnotesize", gap=0)
        for j, v in enumerate(comp):
            p = [(x0 + j * cw, y), (x0 + (j + 1) * cw, y), (x0 + (j + 1) * cw, y - rh), (x0 + j * cw, y - rh)]
            if v:
                c.region(p, color="accent")
            c.polygon(p, color="muted", width=0.6)
            c.label((x0 + (j + 0.5) * cw, y - rh / 2), str(v), pos="center", size="footnotesize", gap=0,
                    color="accent" if v else "muted")
