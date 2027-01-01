"""A14, Chapter 10, fig:cln-polymorphism. The majority operation on {0, 1} applied to the rows (0, 1), (0, 0) and
(1, 1), three members of the order <=. It acts on the two columns and gives (0, 1). Checked: each row lies in <=,
the column values are maj(0, 0, 1) = 0 and maj(1, 0, 1) = 1, and the result lies in <=; moreover maj preserves <=
for all 27 choices of three rows."""

from itertools import product

from mhb.figlib import figure


def maj(x, y, z):
    return (x & y) | (x & z) | (y & z)


LEQ = [(a, b) for a in (0, 1) for b in (0, 1) if a <= b]
ROWS = [(0, 1), (0, 0), (1, 1)]
assert all(r in LEQ for r in ROWS)
OUT = tuple(maj(*(r[j] for r in ROWS)) for j in range(2))
assert OUT == (0, 1) and OUT in LEQ
for rs in product(LEQ, repeat=3):
    assert tuple(maj(*(r[j] for r in rs)) for j in range(2)) in LEQ

ALT = ("A small table with two columns, numbered 1 and 2. Its rows are r1 = (0, 1), r2 = (0, 0) and r3 = (1, 1), "
       "each with a check that it lies in the order. Below a line, the row maj(r1, r2, r3) = (0, 1), computed "
       "column by column, also lies in the order.")


@figure("a14-cln-polymorphism", size=(3.2, 1.7), alt=ALT)
def polymorphism(c):
    xs = [1.6, 2.4]
    for j, x in enumerate(xs):
        c.label((x, 0.45), str(j + 1), pos="center", color="muted", size="scriptsize")
    for i, r in enumerate(ROWS):
        y = -0.5 * i
        c.label((0.6, y), f"r_{i + 1}", pos="center", size="scriptsize")
        for x, v in zip(xs, r):
            c.label((x, y), str(v), pos="center", size="scriptsize")
        c.label((3.5, y), rf"{r[0]} \leq {r[1]}", pos="center", color="muted", size="scriptsize")
    y0 = -1.5
    c.segment((0.1, y0 + 0.2), (4.1, y0 + 0.2), color="muted", width=0.5)
    c.label((0.6, y0 - 0.1), r"\operatorname{maj}", pos="center", color="series1", size="scriptsize")
    for x, v in zip(xs, OUT):
        c.label((x, y0 - 0.1), str(v), pos="center", color="series1", size="scriptsize")
    c.label((3.5, y0 - 0.1), rf"{OUT[0]} \leq {OUT[1]}", pos="center", color="series1", size="scriptsize")
