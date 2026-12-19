"""A6, Chapter 11, fig:artw-rq8. R[Q_8] = R^4 x H, split by the central idempotents (1 + z)/2 and (1 - z)/2.

Here z = -1 is the central element of order 2 of Q_8. The program models Q_8 as the 8 unit quaternions +-1, +-i,
+-j, +-k, builds the group algebra over Q, and checks: e+ and e- are central orthogonal idempotents with sum 1; the
ideals e+ R[Q_8] and e- R[Q_8] have dimension 4 each; e+ R[Q_8] has the four characters of Q_8/<z> = C_2 x C_2 with
the signs drawn; and in e- R[Q_8] the images of i and j satisfy i^2 = j^2 = (ij)^2 = -1 as in H.
"""

from fractions import Fraction as Q
from itertools import product

from mhb.figlib import FULL, figure

U = ["1", "i", "j", "k"]
TAB = {("1", x): (1, x) for x in U} | {(x, "1"): (1, x) for x in U}
TAB |= {(x, x): (-1, "1") for x in "ijk"}
TAB |= {("i", "j"): (1, "k"), ("j", "k"): (1, "i"), ("k", "i"): (1, "j"),
        ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"), ("i", "k"): (-1, "j")}
G = [(s, u) for s in (1, -1) for u in U]


def gmul(g, h):
    s, w = TAB[(g[1], h[1])]
    return (g[0] * h[0] * s, w)


def amul(x, y):
    out = {g: Q(0) for g in G}
    for g, a in x.items():
        for h, b in y.items():
            out[gmul(g, h)] += a * b
    return out


def elem(**coef):
    x = {g: Q(0) for g in G}
    for g, a in coef.items():
        x[g] = a
    return x


def basis(g):
    return {h: Q(int(h == g)) for h in G}


def rank(rows):
    rows = [r[:] for r in rows]
    r = 0
    for col in range(len(rows[0])):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col] / rows[r][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


ONE, Z = basis((1, "1")), basis((-1, "1"))
EP = {g: (ONE[g] + Z[g]) / 2 for g in G}
EM = {g: (ONE[g] - Z[g]) / 2 for g in G}
assert amul(EP, EP) == EP and amul(EM, EM) == EM and all(v == 0 for v in amul(EP, EM).values())
assert all(amul(e, basis(g)) == amul(basis(g), e) for e in (EP, EM) for g in G)
for e in (EP, EM):
    assert rank([[amul(e, basis(g))[h] for h in G] for g in G]) == 4
SIGNS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
for si, sj in SIGNS:
    chi = {(s, u): {"1": 1, "i": si, "j": sj, "k": si * sj}[u] for s, u in G}
    assert all(chi[gmul(g, h)] == chi[g] * chi[h] for g, h in product(G, repeat=2))
I_, J_ = amul(EM, basis((1, "i"))), amul(EM, basis((1, "j")))
MINUS = {g: -EM[g] for g in G}
assert amul(I_, I_) == MINUS and amul(J_, J_) == MINUS
IJ = amul(I_, J_)
assert amul(IJ, IJ) == MINUS and IJ == amul(EM, basis((1, "k")))

ALT = ("Left: four squares in a row, each labelled R, the image of e plus, which is 1 plus z over 2. Under each "
       "square is a sign pattern: i maps to plus or minus 1 and j maps to plus or minus 1, in the four ways. Right: a "
       "larger square labelled H and dim 4, the image of e minus, which is 1 minus z over 2. Under the picture: R of "
       "Q 8 is isomorphic to R to the 4 times H, and 8 = 1 + 1 + 1 + 1 + 4.")


def sg(v):
    return "+" if v > 0 else "-"


@figure("a6-artw-rq8", size=(FULL, 2.0), alt=ALT)
def rq8(c):
    s = 0.8
    for n, (si, sj) in enumerate(SIGNS):
        x = n * (s + 0.15)
        c.region([(x, 0), (x + s, 0), (x + s, s), (x, s)], color="series1", k=0.8, edge="series1")
        c.label((x + s / 2, s / 2), r"\mathbb{R}", pos="center", size="footnotesize")
        c.label((x + s / 2, -0.05), rf"i \mapsto {sg(si)}1,\ j \mapsto {sg(sj)}1", pos="below", size="tiny",
                color="muted")
    c.label((2 * (s + 0.15) - 0.075, s + 0.1), r"e_+ = \tfrac{1}{2}(1 + z)", pos="above", size="scriptsize",
            color="series1")
    x0 = 4 * (s + 0.15) + 0.8
    c.region([(x0, 0), (x0 + 2 * s, 0), (x0 + 2 * s, 2 * s), (x0, 2 * s)], color="series2", k=0.8, edge="series2")
    c.label((x0 + s, s), r"\mathbb{H}", pos="center", size="footnotesize")
    c.label((x0 + s, -0.05), r"\dim 4", pos="below", size="scriptsize", color="muted")
    c.label((x0 + s, 2 * s + 0.1), r"e_- = \tfrac{1}{2}(1 - z)", pos="above", size="scriptsize", color="series2")
    c.label((x0 / 2 + 0.5, -0.75), r"\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}, \quad 8 = 1 + 1 + 1 + 1 + 4",
            pos="center", size="footnotesize")
