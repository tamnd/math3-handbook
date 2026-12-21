"""A9, Chapter 3, fig:nsol-series-table. The two series of b_n and n_n for n = 3, 4, 5, 6.

A table with one column for each n and four rows: the derived series and the lower central series of b_n and of
n_n. Each cell lists the dimensions that alg:nsol-derived-series and alg:nsol-lower-central record, up to the first
term that is 0 or equal to the term before. Cells that end in 0 are shaded. The program runs both algorithms with
exact fractions and checks the table against the closed forms: the lower central series of b_n stops at n_n, of
dimension n(n - 1)/2, and the terms of n_n are the spans N_a of the matrix units of level at least a.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def units(n, lo):
    """Matrix units of level at least lo, as dicts {(i, j): 1}."""
    return [{(i, j): Fraction(1)} for i in range(n) for j in range(n) if j - i >= lo]


def bracket(a, b):
    out = {}
    for (i, j), s in a.items():
        for (k, l), t in b.items():
            if j == k:
                out[(i, l)] = out.get((i, l), 0) + s * t
            if l == i:
                out[(k, j)] = out.get((k, j), 0) - s * t
    return {key: v for key, v in out.items() if v}


def basis(mats):
    out = []
    for m in mats:
        v = dict(m)
        for piv, b in out:
            if v.get(piv):
                f = v[piv] / b[piv]
                for key, x in b.items():
                    v[key] = v.get(key, 0) - f * x
                v = {key: x for key, x in v.items() if x}
        if v:
            out.append((min(v), v))
    return [b for _, b in out]


def derived(gens):
    b, dims = basis(gens), []
    dims.append(len(b))
    while True:
        nb = basis([bracket(x, y) for x in b for y in b])
        dims.append(len(nb))
        if not nb or len(nb) == len(b):
            return dims
        b = nb


def lower(gens):
    a = basis(gens)
    b, dims = a, [len(a)]
    while True:
        nb = basis([bracket(x, y) for x in a for y in b])
        dims.append(len(nb))
        if not nb or len(nb) == len(b):
            return dims
        b = nb


def level_dim(n, a):
    return sum(n - d for d in range(max(a, 0), n))


NS = [3, 4, 5, 6]
TABLE = {n: [derived(units(n, 0)), lower(units(n, 0)), derived(units(n, 1)), lower(units(n, 1))] for n in NS}
for n in NS:
    bd, bl, nd, nl = TABLE[n]
    assert bl == [n * (n + 1) // 2, n * (n - 1) // 2, n * (n - 1) // 2]
    assert nl == [level_dim(n, a) for a in range(1, n + 1)]
    m, expect = 1, [level_dim(n, 1)]
    while expect[-1]:
        m *= 2
        expect.append(level_dim(n, m))
    assert nd == expect and bd == [level_dim(n, 0)] + expect
assert TABLE[3][0] == [6, 3, 1, 0] and TABLE[4][3] == [6, 3, 1, 0]

ROWS = [r"\mathfrak{b}_n \text{, derived}", r"\mathfrak{b}_n \text{, lower central}",
        r"\mathfrak{n}_n \text{, derived}", r"\mathfrak{n}_n \text{, lower central}"]
ALT = "A table of dimensions. " + " ".join(
    f"For n = {n}: b_n derived {TABLE[n][0]}, b_n lower central {TABLE[n][1]}, n_n derived {TABLE[n][2]}, "
    f"n_n lower central {TABLE[n][3]}." for n in NS) + " The cells that end in 0 are shaded."

LW, CW, RH = 1.5, 0.95, 0.3


@figure("a9-nsol-series-table", size=(FULL, 1.9), alt=ALT)
def table(c):
    for k, n in enumerate(NS):
        c.label((LW + (k + 0.5) * CW, 0.5 * RH), f"n = {n}", pos="center", size="footnotesize")
    c.segment((0, 0), (LW + 4 * CW, 0), color="muted", width=0.5)
    for r, name in enumerate(ROWS):
        y = -(r + 0.5) * RH
        c.label((0, y), name, pos="right", size="footnotesize")
        for k, n in enumerate(NS):
            dims = TABLE[n][r]
            x0 = LW + k * CW
            if dims[-1] == 0:
                c.polygon([(x0 + 0.03, y - RH / 2 + 0.03), (x0 + CW - 0.03, y - RH / 2 + 0.03),
                           (x0 + CW - 0.03, y + RH / 2 - 0.03), (x0 + 0.03, y + RH / 2 - 0.03)],
                          fill=tint("accent", 0.85), color=None)
            c.label((x0 + CW / 2, y), ", ".join(map(str, dims)), pos="center", size="scriptsize")
