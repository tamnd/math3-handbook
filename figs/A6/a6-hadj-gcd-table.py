"""A6, Chapter 6, fig:hadj-gcd-table. The table of gcd(d_i, e_j) and its degrees for ex:hadj-gcd-table.

Rows d_1 = x - 1 and d_2 = (x - 1)^2 (x - 2); columns e_1 = x - 2 and e_2 = (x - 1)(x - 2)^2. Each cell gives the gcd
and its degree, and the degrees 0, 1, 1, 2 add up to 4. The program stores each polynomial by the multiplicities of its
roots 1 and 2, takes the gcd as the smaller multiplicity of each root, checks that d_1 | d_2 and e_1 | e_2, that both
matrices are 4 by 4, and that the total is 4.
"""

from mhb.figlib import FULL, figure

D = [{1: 1, 2: 0}, {1: 2, 2: 1}]
E = [{1: 0, 2: 1}, {1: 1, 2: 2}]


def gcd(p, q):
    return {r: min(p[r], q[r]) for r in (1, 2)}


def deg(p):
    return sum(p.values())


def tex(p):
    parts = []
    for r in (1, 2):
        if p[r] == 1:
            parts.append(f"(x - {r})")
        elif p[r] > 1:
            parts.append(f"(x - {r})^{p[r]}")
    if len(parts) == 1 and parts[0].endswith(")") and "^" not in parts[0]:
        return parts[0][1:-1]
    return "".join(parts) or "1"


assert all(D[0][r] <= D[1][r] for r in (1, 2)) and all(E[0][r] <= E[1][r] for r in (1, 2))
assert sum(map(deg, D)) == sum(map(deg, E)) == 4
TABLE = [[gcd(d, e) for e in E] for d in D]
assert [[deg(g) for g in row] for row in TABLE] == [[0, 1], [1, 2]]
assert sum(deg(g) for row in TABLE for g in row) == 4

ALT = ("A table with two rows and two columns. The rows are d 1 equal to x minus 1 and d 2 equal to (x minus 1) "
       "squared (x minus 2). The columns are e 1 equal to x minus 2 and e 2 equal to (x minus 1)(x minus 2) squared. "
       "The cells hold the gcds 1, x minus 1, x minus 2 and (x minus 1)(x minus 2), with degrees 0, 1, 1 and 2. "
       "The cells of positive degree are shaded in the accent colour. Beside the table: the sum is 4.")

W, H = 2.4, 0.75


@figure("a6-hadj-gcd-table", size=(FULL, 1.8), alt=ALT)
def gcd_table(c):
    for j, e in enumerate(E):
        c.label((j * W + W / 2, 0.3), f"e_{j + 1} = {tex(e)}", pos="center", size="footnotesize")
    for i, d in enumerate(D):
        c.label((-0.1, -(i + 0.5) * H), f"d_{i + 1} = {tex(d)}", pos="left", size="footnotesize")
        for j in range(len(E)):
            g = TABLE[i][j]
            x0, y0 = j * W, -(i + 1) * H
            box = [(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)]
            if deg(g):
                c.region(box, color="accent")
            c.path(box, closed=True, color="muted", width=0.5)
            c.label((x0 + W / 2, y0 + H / 2), f"{tex(g)},\\ \\deg {deg(g)}", pos="center", gap=0,
                    size="footnotesize")
    c.label((2 * W + 0.3, -H), r"0 + 1 + 1 + 2 = 4", pos="right", size="footnotesize", color="accent")
