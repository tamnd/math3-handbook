"""D6, Chapter 2, fig:symf-involution. The eight pairs (S, beta) of the weight x1 x2^2 x3 in the sum of (-1)^i e_i h_(n-i).

The program lists the pairs: S is a set of indices and x^beta a monomial with prod_(j in S) x_j * x^beta equal to
x1 x2^2 x3. It checks that there are 8 pairs, that the move of the largest letter x3 matches them in 4 pairs of
opposite signs, and that the signed sum is 0.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

WEIGHT = (1, 2, 1)
PAIRS = []
for k in range(4):
    for S in combinations(range(3), k):
        beta = tuple(WEIGHT[j] - (j in S) for j in range(3))
        if min(beta) >= 0:
            PAIRS.append((S, beta))
assert len(PAIRS) == 8
assert sum((-1) ** len(S) for S, _ in PAIRS) == 0


def move(pair):
    S, beta = pair
    j = 2  # the largest index that occurs in the weight
    if j in S:
        return tuple(i for i in S if i != j), tuple(b + (i == j) for i, b in enumerate(beta))
    return tuple(sorted(S + (j,))), tuple(b - (i == j) for i, b in enumerate(beta))


ROWS = [p for p in PAIRS if 2 not in p[0]]
assert len(ROWS) == 4 and all(move(move(p)) == p and move(p) in PAIRS for p in PAIRS)


def mono(e):
    out = []
    for i, a in enumerate(e):
        if a == 1:
            out.append(f"x_{i + 1}")
        elif a > 1:
            out.append(f"x_{i + 1}^{a}")
    return " ".join(out) if out else "1"


def text(pair):
    S, beta = pair
    sign = "+" if len(S) % 2 == 0 else "-"
    return rf"{sign}\;\; {mono(tuple(int(j in S) for j in range(3)))} \;\mid\; {mono(beta)}"


ALT = ("Four rows, each with two entries joined by a double arrow labelled x3. An entry shows a sign, the product "
       "of the set S (from e) and, after a bar, the monomial beta (from h). Rows: plus 1 bar x1 x2 squared x3 with "
       "minus x3 bar x1 x2 squared; minus x1 bar x2 squared x3 with plus x1 x3 bar x2 squared; minus x2 bar x1 x2 x3 "
       "with plus x2 x3 bar x1 x2; plus x1 x2 bar x2 x3 with minus x1 x2 x3 bar x2.")


@figure("d6-symf-involution", size=(FULL * 0.7, 1.7), alt=ALT)
def involution(c):
    for r, p in enumerate(ROWS):
        y = -r * 0.42
        q = move(p)
        c.label((0.0, y), text(p), pos="center", size="small")
        c.label((2.5, y), text(q), pos="center", size="small")
        c.arrow((0.9, y), (1.6, y), color="muted", width=style.CONSTR)
        c.arrow((1.6, y), (0.9, y), color="muted", width=style.CONSTR)
        c.label((1.25, y + 0.03), "x_3", pos="above", size="footnotesize", color="accent")
