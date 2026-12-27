"""F8, Chapter 3, fig:ulpr-reduct. Ultraproduct and reduct commute.

The program checks the square on a finite case, where each ultrafilter is principal: three structures with the universe
{0, 1, 2}, one relation R that both languages have and one relation S that only the larger language has.
"""

from itertools import product

from mhb.figlib import FULL, figure

SIZE, INDEX = 3, range(3)
BIG = [{"R": {(a, b) for a in range(SIZE) for b in range(SIZE) if (a + i * b) % 3 == 1},
        "S": {(a, b) for a in range(SIZE) for b in range(SIZE) if a * b % 3 == i}} for i in INDEX]


def reduct(m, symbols):
    return {s: m[s] for s in symbols}


def ultraproduct(factors, k):
    """The ultraproduct for the principal ultrafilter at k: classes are given by the value at k."""
    lists = list(product(range(SIZE), repeat=len(factors)))
    return {s: {(a[k], b[k]) for a in lists for b in lists
                if k in {i for i in INDEX if (a[i], b[i]) in factors[i][s]}} for s in factors[0]}


for k in INDEX:
    assert reduct(ultraproduct(BIG, k), "R") == ultraproduct([reduct(m, "R") for m in BIG], k)

ALT = ("A square of four structures. Above: the family of the L'-structures M'_i, and to the right the ultraproduct "
       "of the M'_i. Below: the family of the L-structures M_i, and to the right the ultraproduct of the M_i. The two "
       "horizontal arrows have the word ultraproduct, and the two vertical arrows have the words forget symbols.")


@figure("f8-ulpr-reduct", size=(FULL * 0.85, 1.45), alt=ALT)
def square(c):
    X, Y, dx, dy = 6.0, 2.1, 1.35, 0.38
    corner = {(0, Y): r"(\mathfrak{M}'_i)_{i \in I}", (X, Y): r"\prod_{i \in I} \mathfrak{M}'_i / U",
              (0, 0): r"(\mathfrak{M}_i)_{i \in I}", (X, 0): r"\prod_{i \in I} \mathfrak{M}_i / U"}
    for p, tex in corner.items():
        c.label(p, tex, pos="center", size="small")
    for y in (0, Y):
        c.arrow((dx, y), (X - dx - 0.1, y), color="accent", width=0.9)
        c.text((X / 2, y), "ultraproduct", pos="above", size="footnotesize", gap=3)
    for x, side in ((0, "left"), (X, "right")):
        c.arrow((x, Y - dy), (x, dy), color="ink", width=0.9)
        c.text((x, Y / 2), "forget symbols", pos=side, size="footnotesize", gap=4)
