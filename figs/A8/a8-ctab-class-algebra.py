"""A8, Chapter 4, fig:ctab-class-algebra. The products of the class sums of S_3.

The program lists S_3, with the class sums z_1 (the identity), z_t (the three transpositions) and z_c (the two
3-cycles). It multiplies the class sums in the group algebra as dictionaries of coefficients and checks
z_t z_t = 3 z_1 + 3 z_c, z_t z_c = z_c z_t = 2 z_t and z_c z_c = 2 z_1 + z_c. It checks these constants against the
formula (|C_i||C_j|/|G|) sum_chi chi(g_i) chi(g_j) conj(chi(g_k))/chi(1) with the table of S_3, and it tabulates
the nine products of two transpositions: three are 1 and each 3-cycle comes up three times.
"""

import itertools
from collections import Counter
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

PERMS = list(itertools.permutations(range(3)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(3))


def kind(p):
    fixed = sum(1 for i in range(3) if p[i] == i)
    return {3: "1", 1: "t", 0: "c"}[fixed]


CLASS = {k: [p for p in PERMS if kind(p) == k] for k in "1tc"}
SIZE = {k: len(v) for k, v in CLASS.items()}
assert SIZE == {"1": 1, "t": 3, "c": 2}


def product(i, j):
    cnt = Counter(mul(x, y) for x in CLASS[i] for y in CLASS[j])
    out = {}
    for k in "1tc":
        vals = {cnt[g] for g in CLASS[k]}
        assert len(vals) == 1
        out[k] = vals.pop()
    return out


A = {(i, j): product(i, j) for i in "1tc" for j in "1tc"}
assert A[("t", "t")] == {"1": 3, "t": 0, "c": 3}
assert A[("t", "c")] == A[("c", "t")] == {"1": 0, "t": 2, "c": 0}
assert A[("c", "c")] == {"1": 2, "t": 0, "c": 1}
TABLE = {"1": {"1": 1, "t": 1, "c": 1}, "s": {"1": 1, "t": -1, "c": 1}, "x": {"1": 2, "t": 0, "c": -1}}
for (i, j), row in A.items():
    for k in "1tc":
        f = Fraction(SIZE[i] * SIZE[j], 6) * sum(Fraction(ch[i] * ch[j] * ch[k], ch["1"]) for ch in TABLE.values())
        assert f == row[k]

NAMES = {"1": "z_1", "t": "z_t", "c": "z_c"}


def tex(row):
    parts = [(f"{n} " if n > 1 else "") + NAMES[k] for k, n in row.items() if n]
    return " + ".join(parts)


T = [(0, 1), (0, 2), (1, 2)]


def transposition(a, b):
    p = list(range(3))
    p[a], p[b] = b, a
    return tuple(p)


def cyc_tex(p):
    if kind(p) == "1":
        return "1"
    return r"(1\," + str(p[0] + 1) + r"\," + str(p[p[0]] + 1) + ")"


PROD = [[mul(transposition(*a), transposition(*b)) for b in T] for a in T]
cnt = Counter(g for row in PROD for g in row)
assert cnt[(0, 1, 2)] == 3 and all(cnt[g] == 3 for g in CLASS["c"])

ALT = ("Left: a three by three table of the products of the class sums of S 3, with rows and columns z 1, z t, z c: "
       "z t times z t is 3 z 1 plus 3 z c, z t times z c is 2 z t, z c times z c is 2 z 1 plus z c, and z 1 times "
       "anything is that thing. Right: the nine products of two transpositions (1 2), (1 3), (2 3); the three on "
       "the diagonal are 1, and each of the two 3-cycles (1 2 3) and (1 3 2) comes up three times.")


@figure("a8-ctab-class-algebra", size=(FULL, 1.9), alt=ALT)
def class_algebra(c):
    x0, cw, rh, top = 0.0, 1.7, 0.48, 1.0
    keys = "1tc"
    xs = [x0 + 0.8 + cw * (j + 0.5) for j in range(3)]
    for x, k in zip(xs, keys):
        c.label((x, top), NAMES[k], pos="center", size="footnotesize")
    line = top - 0.25
    c.segment((x0, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 0.8, top + 0.25), (x0 + 0.8, line - 3 * rh), color="muted", width=0.4)
    for i, a in enumerate(keys):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.4, y), NAMES[a], pos="center", size="footnotesize")
        for x, b in zip(xs, keys):
            if (a, b) == ("t", "t"):
                c.region([(x - cw / 2 + 0.06, y - rh / 2 + 0.04), (x + cw / 2 - 0.06, y - rh / 2 + 0.04),
                          (x + cw / 2 - 0.06, y + rh / 2 - 0.04), (x - cw / 2 + 0.06, y + rh / 2 - 0.04)],
                         color="accent", k=0.85)
            c.label((x, y), tex(A[(a, b)]), pos="center", size="footnotesize")
    x1, cw2 = 7.4, 1.25
    xs2 = [x1 + 0.9 + cw2 * (j + 0.5) for j in range(3)]
    heads = [r"(" + str(a + 1) + r"\," + str(b + 1) + ")" for a, b in T]
    for x, h in zip(xs2, heads):
        c.label((x, top), h, pos="center", size="footnotesize")
    c.segment((x1, line), (xs2[-1] + cw2 / 2, line), color="muted", width=0.4)
    c.segment((x1 + 0.9, top + 0.25), (x1 + 0.9, line - 3 * rh), color="muted", width=0.4)
    for i, h in enumerate(heads):
        y = line - rh * (i + 0.5)
        c.label((x1 + 0.45, y), h, pos="center", size="footnotesize")
        for x, g in zip(xs2, PROD[i]):
            col = "muted" if kind(g) == "1" else "ink"
            c.label((x, y), cyc_tex(g), pos="center", size="footnotesize", color=col)
    c.arrow((xs[-1] + cw / 2 + 0.2, line - 1.5 * rh), (x1 - 0.2, line - 1.5 * rh), color="accent", width=0.6)
