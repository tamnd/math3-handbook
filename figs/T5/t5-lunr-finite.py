"""T5, Chapter 6, fig:lunr-finite. The fields of the Eisenstein polynomials x^2 + ax + b over Z_2.

The field is Q_2(sqrt c) for c = (a/2)^2 - b. The program computes the square class of c for all a modulo 32 and b modulo
64, and checks that it depends only on a modulo 8 and b modulo 16.
"""

from mhb.figlib import FULL, figure, tint


def square_class(c):
    k = 0
    while c % 2 == 0:
        c, k = c // 2, k + 1
    return c % 8 * (2 if k % 2 else 1)


COLS, ROWS = [2, 6, 0, 4], [2, 6, 10, 14]
CELL = {}
for a in COLS:
    for b in ROWS:
        found = {square_class((a // 2 + 4 * s) ** 2 - b - 16 * t) for s in range(4) for t in range(4)}
        assert len(found) == 1
        CELL[a, b] = found.pop()
assert {CELL[a, b] for a in (2, 6) for b in ROWS} == {3, 7}
assert all(sorted(CELL[a, b] for b in ROWS) == [2, 6, 10, 14] for a in (0, 4))

ALT = ("A table with four columns for a = 2, 6, 0, 4 modulo 8 and four rows for b = 2, 6, 10, 14 modulo 16. In "
       "the columns 2 and 6 the entries are 7, 3, 7, 3. In the column 0 they are 14, 10, 6, 2, and in the column "
       "4 they are 2, 14, 10, 6. The first two columns are shaded and have v(a) = 1. The others have v(a) at "
       "least 2.")


@figure("t5-lunr-finite", size=(FULL * 0.95, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 9.4, -4.2, 1.75)
    for i, a in enumerate(COLS):
        x0 = 2.0 * i + (0.35 if i > 1 else 0.0)
        c.label((x0 + 1, 0.28), str(a), pos="center", size="footnotesize", color="muted", gap=0)
        for r, b in enumerate(ROWS):
            wild = a % 4 == 2
            c.polygon([(x0, -r - 1), (x0 + 2, -r - 1), (x0 + 2, -r), (x0, -r)], color="ink", width=0.7,
                      fill=tint("accent", (0.6 if CELL[a, b] == 7 else 0.85)) if wild else None)
            c.label((x0 + 1, -r - 0.5), str(CELL[a, b]), pos="center", size="small", gap=0)
    for r, b in enumerate(ROWS):
        c.label((-0.4, -r - 0.5), str(b), pos="center", size="footnotesize", color="muted", gap=0)
    c.label((-1.3, 0.28), r"a \bmod 8", pos="center", size="footnotesize", gap=0)
    c.label((-1.3, -2.0), r"b \bmod 16", pos="center", size="footnotesize", gap=0)
    c.brace((0, 0.62), (4, 0.62), "v(a) = 1", size="footnotesize")
    c.brace((4.35, 0.62), (8.35, 0.62), r"v(a) \geq 2", size="footnotesize")
