"""A9, Chapter 3, fig:nsol-lower-central-n4. The lower central series of n_4 as a staircase.

Four 4 x 4 grids. In the grid of L^i the shaded cells are those of level at least i + 1, where the cell (r, s) has
the level s - r. The program computes the lower central series of n_4 with exact fractions. It checks that each term
is the span of the matrix units of its shaded cells, and that the numbers of cells are 6, 3, 1 and 0.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

N = 4


def unit(i, j):
    return tuple(tuple(Fraction(int((r, c) == (i, j))) for c in range(N)) for r in range(N))


def mul(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(N)) for c in range(N)) for r in range(N))


def bracket(a, b):
    ab, ba = mul(a, b), mul(b, a)
    return tuple(tuple(ab[r][c] - ba[r][c] for c in range(N)) for r in range(N))


def basis(mats):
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
    return [b for _, b in out]


def as_mat(v):
    return tuple(tuple(v[r * N:(r + 1) * N]) for r in range(N))


def cells(vectors):
    cs = {(k // N, k % N) for v in vectors for k, x in enumerate(v) if x}
    assert len(cs) == len(vectors)
    return cs


L = [as_mat(v) for v in basis([unit(i, j) for i in range(N) for j in range(N) if i < j])]
TERMS = [basis(L)]
while TERMS[-1]:
    TERMS.append(basis([bracket(a, as_mat(b)) for a in L for b in TERMS[-1]]))
SHAPES = [cells(t) for t in TERMS]
assert [len(s) for s in SHAPES] == [6, 3, 1, 0]
for i, s in enumerate(SHAPES):
    assert s == {(r, c) for r in range(N) for c in range(N) if c - r >= i + 1}

ALT = ("Four 4 by 4 grids in a row, labeled L^0, L^1, L^2 and L^3. In the first, the six cells above the diagonal are "
       "shaded; in the second, the three cells of level at least 2; in the third, only the top right corner; in the "
       "fourth, none. A dashed line marks the diagonal.")

S = 0.24


@figure("a9-nsol-lower-central-n4", size=(FULL, 1.6), panels=4, alt=ALT)
def lower(*panels):
    for i, (c, shape) in enumerate(zip(panels, SHAPES)):
        for r in range(N):
            for col in range(N):
                x0, y0 = col * S, (N - 1 - r) * S
                sq = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
                if (r, col) in shape:
                    c.polygon(sq, fill=tint("accent", 0.88 - 0.13 * (col - r)), color="muted", width=0.4)
                else:
                    c.polygon(sq, color="muted", width=0.4)
        c.segment((0, N * S), (N * S, 0), color="muted", width=0.4, dash="dashed")
        n = len(shape)
        c.label((N * S / 2, -0.04), f"L^{i}", pos="below", size="footnotesize")
        c.text((N * S / 2, N * S + 0.08), f"{n} cell" + ("" if n == 1 else "s"), pos="above", size="footnotesize")
