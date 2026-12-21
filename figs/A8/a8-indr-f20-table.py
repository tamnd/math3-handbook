"""A8, Chapter 5, fig:indr-f20-table. The character table of F_20.

The program builds F_20 as the pairs (a, b) with a != 0 in Z/5, acting by x -> ax + b, finds the conjugacy classes by
brute force, and checks the five classes of sizes 1, 4, 5, 5, 5 with representatives 1, x + 1, 4x, 2x and 3x. It
computes the four linear characters from a = 2^l and the character induced from the character b -> zeta^b of the
translations, by the formula (1/|T|) sum over g of theta(g^-1 h g). It checks that the five rows are orthonormal and
that the induced row is 4, -1, 0, 0, 0. The cells of the table are printed from these values.
"""

import cmath

from mhb.figlib import FULL, figure

N = 5
G = [(a, b) for a in range(1, N) for b in range(N)]


def mul(g, h):
    return ((g[0] * h[0]) % N, (g[0] * h[1] + g[1]) % N)


def inv(g):
    a = pow(g[0], -1, N)
    return (a, (-a * g[1]) % N)


REPS = [(1, 0), (1, 1), (4, 0), (2, 0), (3, 0)]
CLASSES = [{mul(mul(x, r), inv(x)) for x in G} for r in REPS]
assert [len(k) for k in CLASSES] == [1, 4, 5, 5, 5] and sum(len(k) for k in CLASSES) == len(G)
LOG = {pow(2, ell, N): ell for ell in range(4)}
ZETA = cmath.exp(2j * cmath.pi / N)


def linear(k, g):
    return 1j ** (k * LOG[g[0]])


def induced(g):
    tot = 0
    for x in G:
        y = mul(mul(inv(x), g), x)
        if y[0] == 1:
            tot += ZETA ** y[1]
    return tot / N


ROWS = [[linear(k, r) for r in REPS] for k in range(4)] + [[induced(r) for r in REPS]]
SIZES = [len(k) for k in CLASSES]
for u in ROWS:
    for v in ROWS:
        ip = sum(n * a * b.conjugate() for n, a, b in zip(SIZES, u, v)) / len(G)
        assert abs(ip - (1 if u is v else 0)) < 1e-9


def show(z):
    re, im = round(z.real), round(z.imag)
    assert abs(z - complex(re, im)) < 1e-9 and (re == 0 or im == 0)
    if im == 0:
        return str(re)
    return {1: "i", -1: "-i"}[im]


TEXT = [[show(z) for z in row] for row in ROWS]
assert TEXT == [["1"] * 5, ["1", "1", "-1", "i", "-i"], ["1", "1", "1", "-1", "-1"], ["1", "1", "-1", "-i", "i"],
                ["4", "-1", "0", "0", "0"]]

ALT = ("A table with columns for the classes 1, x + 1, 4x, 2x and 3x, of sizes 1, 4, 5, 5 and 5. Rows chi 0: 1, 1, "
       "1, 1, 1. chi 1: 1, 1, -1, i, -i. chi 2: 1, 1, 1, -1, -1. chi 3: 1, 1, -1, -i, i. Ind theta: 4, -1, 0, 0, 0, "
       "with the three zeros in tinted cells.")
HEAD = ["1", "x + 1", "4x", "2x", "3x"]
NAMES = [r"\chi_0", r"\chi_1", r"\chi_2", r"\chi_3", r"\operatorname{Ind}\theta"]


@figure("a8-indr-f20-table", size=(FULL, 2.6), alt=ALT)
def table(c):
    w, h, x0 = 0.75, 0.36, 1.2
    ncol, nrow = len(HEAD), len(NAMES)
    top = (nrow + 2) * h
    for j in range(2, ncol):
        y = 0.0
        c.polygon([(x0 + j * w, y), (x0 + (j + 1) * w, y), (x0 + (j + 1) * w, y + h), (x0 + j * w, y + h)],
                  fill="accent!18", color=None)
    for j, name in enumerate(HEAD):
        c.label((x0 + (j + 0.5) * w, top - 0.5 * h), name, pos="center", size="scriptsize")
        c.label((x0 + (j + 0.5) * w, top - 1.5 * h), str(SIZES[j]), pos="center", size="scriptsize", color="muted")
    c.text((x0 - 0.15, top - 1.5 * h), "size", pos="left", size="scriptsize", color="muted")
    for i, name in enumerate(NAMES):
        y = (nrow - 1 - i) * h
        c.label((x0 - 0.15, y + 0.5 * h), name, pos="left", size="scriptsize")
        for j in range(ncol):
            c.label((x0 + (j + 0.5) * w, y + 0.5 * h), TEXT[i][j], pos="center", size="scriptsize")
    c.segment((x0 - 1.2, nrow * h), (x0 + ncol * w, nrow * h), color="muted", width=0.5)
    c.segment((x0 - 1.2, (nrow + 1) * h), (x0 + ncol * w, (nrow + 1) * h), color="muted", width=0.4)
    c.segment((x0 - 1.2, h), (x0 + ncol * w, h), color="muted", width=0.4)
    c.segment((x0, 0), (x0, top), color="muted", width=0.5)
