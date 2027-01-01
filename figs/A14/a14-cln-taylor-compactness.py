"""A14, Chapter 10, fig:cln-taylor-compactness. A point c of X = prod [n_f] picks one coordinate in each column.
For a ternary f and pi = (1, 1, 2), the minor f^pi is binary, and c lies in K_{f, pi} when c(f^pi) = pi(c(f)).
Checked: with c(f) = 3 and c(f^pi) = 2 the condition holds; of the 6 choices of (c(f), c(f^pi)), exactly 3 lie in
K_{f, pi}, one for each value of c(f)."""

from itertools import product

from mhb.figlib import figure

PI = {1: 1, 2: 1, 3: 2}
CF, CFP, CG = 3, 2, 1
assert CFP == PI[CF]
good = [(i, j) for i, j in product((1, 2, 3), (1, 2)) if j == PI[i]]
assert len(good) == 3 and sorted(i for i, _ in good) == [1, 2, 3]

ALT = ("Three columns of dots, headed f, f superscript pi, and g. The column f has the dots 1, 2, 3, the column f pi "
       "has the dots 1, 2, and the column g has the dots 1 to 4. Grey arrows go from 1 and 2 of f to 1 of f pi and "
       "from 3 of f to 2 of f pi. The chosen dots are 3 in f, 2 in f pi and 1 in g, and the arrow from 3 to 2 is "
       "drawn in colour.")


def y(i):
    return -0.6 * i


@figure("a14-cln-taylor-compactness", size=(4.0, 2.1), alt=ALT)
def compactness(c):
    cols = [(0.0, "f", 3, CF, "left"), (2.2, r"f^\pi", 2, CFP, "right"), (4.4, "g", 4, CG, "left")]
    for x, name, n, pick, side in cols:
        c.label((x, 0.0), name, pos="center", size="scriptsize")
        for i in range(1, n + 1):
            chosen = i == pick
            c.point((x, y(i)), r=2.2 if chosen else 1.6, hollow=not chosen, color="series1" if chosen else "ink")
            c.label((x, y(i)), str(i), pos=side, size="scriptsize")
    for i, j in PI.items():
        chosen = i == CF
        c.arrow((0.12, y(i)), (2.08, y(j)), color="series1" if chosen else "muted", width=0.8 if chosen else 0.5)
    c.label((1.1, -0.15), r"\pi", pos="center", size="scriptsize")
    c.text((4.4, -3.0), "other columns: any value", size="scriptsize")
