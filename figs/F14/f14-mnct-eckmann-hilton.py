"""F14, Chapter 1, fig:mnct-eckmann-hilton. The Eckmann-Hilton argument as five squares.

Boxes side by side are multiplied with ·, boxes one above the other with ⋆. The program searches all pairs of products
with a unit on a set with three elements that satisfy the interchange law, and checks on each pair that the five
squares have the same value, by rows and by columns.
"""

from itertools import product

from mhb.figlib import FULL, figure

S = range(3)
SQUARES = [[["a"], ["b"]], [["a", "e"], ["e", "b"]], [["a", "b"]], [["e", "b"], ["a", "e"]], [["b"], ["a"]]]


def unital():
    """The products on {0, 1, 2} with the unit 0, as tables."""
    for w in product(S, repeat=4):
        yield {(x, y): (y if x == 0 else x if y == 0 else w[2 * (x - 1) + y - 1]) for x in S for y in S}


def by_rows(q, v, dot, star):
    r = [v[row[0]] if len(row) == 1 else dot[v[row[0]], v[row[1]]] for row in q]
    return r[0] if len(r) == 1 else star[r[0], r[1]]


def by_columns(q, v, dot, star):
    c = [v[q[0][j]] if len(q) == 1 else star[v[q[0][j]], v[q[1][j]]] for j in range(len(q[0]))]
    return c[0] if len(c) == 1 else dot[c[0], c[1]]


found = 0
tables = list(unital())
for dot in tables:
    for star in tables:
        if all(dot[star[a, b], star[c, d]] == star[dot[a, c], dot[b, d]] for a, b, c, d in product(S, repeat=4)):
            found += 1
            for a, b in product(S, repeat=2):
                v = {"a": a, "b": b, "e": 0}
                vals = {f(q, v, dot, star) for q in SQUARES for f in (by_rows, by_columns)}
                assert len(vals) == 1
assert found > 0

ALT = ("Five squares in a row with equality signs between them. First: a above b. Second: a and e in the upper row, e "
       "and b in the lower row. Third: a and b side by side. Fourth: e and b in the upper row, a and e in the lower "
       "row. Fifth: b above a.")


@figure("f14-mnct-eckmann-hilton", size=(FULL, 1.45), alt=ALT)
def eckmann_hilton(a):
    side, step = 1.6, 2.35
    for i, q in enumerate(SQUARES):
        x0 = i * step
        h, m = side / len(q), len(q[0])
        for r, row in enumerate(q):
            for j, s in enumerate(row):
                w = side / m
                x, y = x0 + j * w, side - (r + 1) * h
                box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
                if s != "e":
                    a.region(box, color="accent" if s == "a" else "ink", k=0.75 if s == "a" else 0.88)
                a.polygon(box, width=0.8)
                a.label((x + w / 2, y + h / 2), s, pos="center", size="small", color="muted" if s == "e" else "ink")
        if i:
            a.label((x0 - (step - side) / 2, side / 2), "=", pos="center", size="small")
    for i, w in enumerate((r"a \star b", "", r"a \cdot b", "", r"b \star a")):
        if w:
            a.label((i * step + side / 2, -0.28), w, pos="center", size="small")
