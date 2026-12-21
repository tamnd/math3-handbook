"""A9, Chapter 3, fig:nsol-derived-b3. The derived series of b_3, with the brackets that make each term.

Four rows, one for each term of the derived series of b_3: a basis of the term as a row of boxes, and its dimension.
Between the rows an arrow names the brackets that give the basis of the next term. The program checks with exact
fractions that each bracket named is right, and that the brackets of each basis span the next term.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

N = 3


def unit(i, j):
    return tuple(tuple(Fraction(int((r, c) == (i, j))) for c in range(N)) for r in range(N))


def mul(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(N)) for c in range(N)) for r in range(N))


def bracket(a, b):
    ab, ba = mul(a, b), mul(b, a)
    return tuple(tuple(ab[r][c] - ba[r][c] for c in range(N)) for r in range(N))


def rank(mats):
    rows = [[x for row in m for x in row] for m in mats]
    out = []
    for v in rows:
        for piv, b in out:
            if v[piv]:
                f = v[piv] / b[piv]
                v = [x - f * y for x, y in zip(v, b)]
        nz = [k for k, x in enumerate(v) if x]
        if nz:
            out.append((nz[0], v))
    return len(out)


E = {(i, j): unit(i - 1, j - 1) for i in range(1, N + 1) for j in range(1, N + 1)}
ROWS = [[(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)], [(1, 2), (2, 3), (1, 3)], [(1, 3)], []]
BRACKETS = [[((1, 1), (1, 2), (1, 2)), ((2, 2), (2, 3), (2, 3)), ((1, 2), (2, 3), (1, 3))],
            [((1, 2), (2, 3), (1, 3))], []]
for (a, b, c) in [t for row in BRACKETS for t in row]:
    assert bracket(E[a], E[b]) == E[c]
for i in range(3):
    term = [E[u] for u in ROWS[i]]
    brs = [bracket(a, b) for a in term for b in term]
    nxt = [E[u] for u in ROWS[i + 1]]
    assert rank(brs) == len(nxt) == rank(brs + nxt)          # the brackets span the next term
    assert all(c in ROWS[i + 1] for _, _, c in BRACKETS[i])  # the named brackets land in it
    assert rank([E[c] for _, _, c in BRACKETS[i]]) == len(nxt)
assert [len(r) for r in ROWS] == [6, 3, 1, 0]


def name(u):
    return f"E_{{{u[0]}{u[1]}}}"


ALT = ("Four rows. Row L^(0) holds six boxes E11, E22, E33, E12, E23, E13, with dimension 6. Row L^(1) holds E12, E23, "
       "E13, dimension 3. Row L^(2) holds E13, dimension 1. Row L^(3) holds 0. Arrows between the rows carry the "
       "brackets [E11, E12] = E12, [E22, E23] = E23 and [E12, E23] = E13, then [E12, E23] = E13.")

W, H, GAP = 0.5, 0.26, 0.08   # the box of a basis vector
DY = 0.72                      # the distance between rows


@figure("a9-nsol-derived-b3", size=(FULL, 2.6), alt=ALT)
def derived(c):
    x0 = 0.75
    for i, row in enumerate(ROWS):
        y = -i * DY
        c.label((0.0, y), f"L^{{({i})}}", pos="center", size="footnotesize")
        if row:
            for k, u in enumerate(row):
                x = x0 + k * (W + GAP)
                c.rounded_rect(x, y - H / 2, x + W, y + H / 2, 0.04, fill=tint("accent", 0.82), color="accent",
                               width=0.5)
                c.label((x + W / 2, y), name(u), pos="center", size="footnotesize")
        else:
            c.label((x0 + W / 2, y), "0", pos="center", size="footnotesize")
        c.text((x0 + 6 * (W + GAP) + 0.25, y), f"dimension {len(row)}", pos="right", size="footnotesize")
    for i, brs in enumerate(BRACKETS):
        ytop, ybot = -i * DY - H / 2 - 0.04, -(i + 1) * DY + H / 2 + 0.04
        c.arrow((x0 + W / 2, ytop), (x0 + W / 2, ybot), color="ink", width=0.6)
        if brs:
            words = r",\ ".join(f"[{name(a)}, {name(b)}] = {name(r)}" for a, b, r in brs)
            c.label((x0 + W / 2 + 0.12, (ytop + ybot) / 2), words, pos="right", size="footnotesize")
