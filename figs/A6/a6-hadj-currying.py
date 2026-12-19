"""A6, Chapter 6, fig:hadj-currying. A bilinear map Z/4 x Z/6 -> Q/Z as a map from Z/6 into Hom(Z/4, Q/Z).

A grid of beta(a, b) = ab/2 mod 1, with a = 0, ..., 3 in the rows and b = 0, ..., 5 in the columns. The odd columns
are shaded: each is the map a -> a/2, and each even column is the zero map. Under the grid, each column is named as a
homomorphism Z/4 -> Q/Z. The program computes the grid with fractions, checks that each column is additive in a and
equal to the zero map or to a -> a/2 according to the parity of b, and that b -> beta(-, b) is additive.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

M, N = 4, 6
GRID = {(a, b): Fr(a * b, 2) % 1 for a in range(M) for b in range(N)}
half = {a: Fr(a, 2) % 1 for a in range(M)}
for b in range(N):
    col = {a: GRID[(a, b)] for a in range(M)}
    assert all(col[(a + a2) % M] == (col[a] + col[a2]) % 1 for a in range(M) for a2 in range(M))
    assert col == (half if b % 2 else {a: 0 for a in range(M)})
for b in range(N):
    for b2 in range(N):
        assert all(GRID[(a, (b + b2) % N)] == (GRID[(a, b)] + GRID[(a, b2)]) % 1 for a in range(M))

ALT = ("A grid of 4 rows and 6 columns. The rows are a equal to 0 to 3 in Z mod 4, and the columns b equal to 0 to "
       "5 in Z mod 6. Each cell holds ab over 2 in Q mod Z, which is 0 or one half. The columns b equal to 1, 3 "
       "and 5 are shaded in the accent colour, and their entries are 0, one half, 0, one half. Under the grid the "
       "even columns are labelled 0 and the odd columns a to a over 2.")

S = 0.55


@figure("a6-hadj-currying", size=(FULL, 2.0), alt=ALT)
def currying(c):
    for (a, b), v in GRID.items():
        x0, y0 = b * S, -(a + 1) * S
        box = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
        if b % 2:
            c.region(box, color="accent")
        c.path(box, closed=True, color="muted", width=0.4)
        c.label((x0 + S / 2, y0 + S / 2), r"\tfrac12" if v else "0", pos="center", gap=0, size="scriptsize")
    for b in range(N):
        c.label((b * S + S / 2, 0.2), f"b = {b}" if b == 0 else str(b), pos="center", gap=0, size="scriptsize")
        c.label((b * S + S / 2, -M * S - 0.25), r"\tfrac{a}{2}" if b % 2 else "0", pos="center", gap=0,
                size="scriptsize", color="accent" if b % 2 else "muted")
    for a in range(M):
        c.label((-0.1, -(a + 0.5) * S), f"a = {a}" if a == 0 else str(a), pos="left", size="scriptsize")
    x = N * S + 0.5
    c.label((x, -0.5), r"\beta(a, b) = \tfrac{ab}{2} \in \mathbb{Q}/\mathbb{Z}", pos="right", size="footnotesize")
    c.label((x, -1.2), r"\text{column } b:\ \beta(-, b) \in \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})",
            pos="right", size="footnotesize")
    c.label((x, -1.9), r"b \mapsto \beta(-, b) \neq 0", pos="right", size="footnotesize", color="accent")
