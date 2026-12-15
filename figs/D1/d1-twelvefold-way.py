"""D1, Chapter 2, fig:twelvefold-way. The twelve counts of k balls into n boxes.

The rows are the four kinds of balls and boxes, different (D) or identical (I); the columns are any placement, at
most one ball per box, and at least one ball per box. A shaded cell is proved in Chapters 1 and 2; any other cell
names the chapters that prove it. The method: for all k, n from 1 to 5 the program lists the functions from [k] to
[n], groups them by permutations of the balls, of the boxes or of both, and checks each of the twelve formulas
against the number of groups, with S(k, j) and p_j(k) computed by their recurrences.
"""

from functools import lru_cache
from itertools import product
from math import comb, factorial

from mhb.figlib import FULL, figure, tint


@lru_cache(None)
def S(k, j):
    if k == 0 or j == 0:
        return 1 if k == j else 0
    return j * S(k - 1, j) + S(k - 1, j - 1)


@lru_cache(None)
def p(k, j):
    """Partitions of k into exactly j positive parts."""
    if k == 0 and j == 0:
        return 1
    if k <= 0 or j <= 0:
        return 0
    return p(k - 1, j - 1) + p(k - j, j)


def falling(n, k):
    out = 1
    for i in range(k):
        out *= n - i
    return out


def brute(k, n):
    fs = list(product(range(n), repeat=k))
    kinds = {
        "DD": lambda f: f,
        "ID": lambda f: tuple(sorted(f)),
        "DI": lambda f: frozenset(frozenset(i for i in range(k) if f[i] == y) for y in set(f)),
        "II": lambda f: tuple(sorted(f.count(y) for y in set(f))),
    }
    out = {}
    for name, key in kinds.items():
        for col, ok in (("any", lambda f: True), ("inj", lambda f: len(set(f)) == k),
                        ("surj", lambda f: len(set(f)) == n)):
            out[name, col] = len({key(f) for f in fs if ok(f)})
    return out


def formula(k, n):
    le = 1 if k <= n else 0
    return {
        ("DD", "any"): n ** k, ("DD", "inj"): falling(n, k), ("DD", "surj"): factorial(n) * S(k, n),
        ("ID", "any"): comb(n + k - 1, k), ("ID", "inj"): comb(n, k), ("ID", "surj"): comb(k - 1, n - 1),
        ("DI", "any"): sum(S(k, j) for j in range(1, n + 1)), ("DI", "inj"): le, ("DI", "surj"): S(k, n),
        ("II", "any"): sum(p(k, j) for j in range(1, n + 1)), ("II", "inj"): le, ("II", "surj"): p(k, n),
    }


for k in range(1, 6):
    for n in range(1, 6):
        assert brute(k, n) == formula(k, n), (k, n)

ROWS = ["DD", "ID", "DI", "II"]
COLS = ["any", "inj", "surj"]
CELLS = {
    ("DD", "any"): (r"n^k", None), ("DD", "inj"): (r"n^{\underline{k}}", None),
    ("DD", "surj"): (r"n!\,S(k,n)", "Ch. 5"),
    ("ID", "any"): (r"\dbinom{n+k-1}{k}", None), ("ID", "inj"): (r"\dbinom{n}{k}", None),
    ("ID", "surj"): (r"\dbinom{k-1}{n-1}", None),
    ("DI", "any"): (r"\sum_{j \le n} S(k,j)", "Ch. 8"), ("DI", "inj"): (r"[k \le n]", None),
    ("DI", "surj"): (r"S(k,n)", "Ch. 5, 8"),
    ("II", "any"): (r"\sum_{j \le n} p_j(k)", "Ch. 7, 8"), ("II", "inj"): (r"[k \le n]", None),
    ("II", "surj"): (r"p_n(k)", "Ch. 8"),
}
assert set(CELLS) == {(r, c) for r in ROWS for c in COLS}
assert sum(1 for v in CELLS.values() if v[1] is None) == 7

ALT = ("A table with four rows and three columns. Row headers: balls D boxes D; balls I boxes D; balls D boxes I; "
       "balls I boxes I. Column headers: any, at most one, at least one. Row 1: n to the k, the falling factorial, "
       "n factorial times S(k, n) marked Ch. 5. Row 2: n + k - 1 choose k, n choose k, k - 1 choose n - 1. Row 3: "
       "the sum of S(k, j) for j up to n marked Ch. 8, [k at most n], S(k, n) marked Ch. 5, 8. Row 4: the sum of "
       "p_j(k) for j up to n marked Ch. 7, 8, [k at most n], p_n(k) marked Ch. 8. The seven cells without a "
       "chapter mark are shaded.")

X0 = 1.1            # the width of the header column
W = 1.38            # the width of a cell
H = 0.5             # the height of a cell
HEAD = {"any": "any", "inj": "at most one", "surj": "at least one"}


@figure("d1-twelvefold-way", size=(FULL, 2.7), alt=ALT)
def table(c):
    for j, col in enumerate(COLS):
        c.text((X0 + j * W + W / 2, 0.2), HEAD[col], pos="center")
    c.text((0.27, 0.2), "balls", pos="center")
    c.text((0.8, 0.2), "boxes", pos="center")
    for i, row in enumerate(ROWS):
        y = -(i + 1) * H
        c.label((0.27, y + H / 2), r"\mathrm{" + row[0] + "}", pos="center")
        c.label((0.8, y + H / 2), r"\mathrm{" + row[1] + "}", pos="center")
        for j, col in enumerate(COLS):
            tex, ch = CELLS[row, col]
            x = X0 + j * W
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="ink", width=0.6,
                      fill=tint("accent", 0.8) if ch is None else "white")
            if ch is None:
                c.label((x + W / 2, y + H / 2), tex, pos="center")
            else:
                c.label((x + W / 2 - 0.12, y + H / 2), tex, pos="center")
                c.text((x + W - 0.05, y + 0.08), ch, pos="above left", size="scriptsize", color="muted")
