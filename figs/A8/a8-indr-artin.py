"""A8, Chapter 5, fig:indr-artin. The proof of Artin's induction theorem for the sign character of S_3.

The program builds S_3, its cyclic subgroups, the function theta_A (|A| on the generators of A, 0 elsewhere), and the
induced class functions Ind_A(theta_A Res sgn) by the formula (1/|A|) sum over g of f(g^-1 x g). It checks the values
6, 0, 0 for A = 1, 0, -2, 0 for each subgroup of order 2, 0, 0, 6 for C_3, and the sum 6, -6, 6 = |G| sgn on the
classes of 1, (1 2) and (1 2 3). The bars are drawn from these values.
"""

import itertools

from mhb.figlib import FULL, figure

G = list(itertools.permutations(range(3)))
E = (0, 1, 2)


def mul(g, h):
    return tuple(g[h[i]] for i in range(3))


def inv(g):
    out = [0] * 3
    for i, gi in enumerate(g):
        out[gi] = i
    return tuple(out)


def sgn(g):
    return (-1) ** sum(g[i] > g[j] for i in range(3) for j in range(i + 1, 3))


def generated(g):
    out, x = {E}, g
    while x != E:
        out.add(x)
        x = mul(x, g)
    return frozenset(out)


CYCLIC = sorted({generated(g) for g in G}, key=len)
assert [len(a) for a in CYCLIC] == [1, 2, 2, 2, 3]


def term(a):
    def f(x):
        return len(a) * sgn(x) if x in a and generated(x) == a else 0
    return lambda x: sum(f(mul(mul(inv(g), x), g)) for g in G) / len(a)


REPS = [E, (1, 0, 2), (1, 2, 0)]
VALS = [[term(a)(r) for r in REPS] for a in CYCLIC]
assert VALS[0] == [6, 0, 0] and VALS[4] == [0, 0, 6] and all(v == [0, -2, 0] for v in VALS[1:4])
TOTAL = [sum(v[k] for v in VALS) for k in range(3)]
assert TOTAL == [6 * sgn(r) for r in REPS] == [6, -6, 6]
PANELS = [(r"A = 1", VALS[0], None), (r"A \cong C_2", [3 * x for x in VALS[1]], r"3 \cdot (-2)"),
          (r"A = C_3", VALS[4], None), (r"\text{sum}", TOTAL, None)]

ALT = ("Four bar charts on the classes 1, (1 2), (1 2 3) of S_3. A = 1: bars 6, 0, 0. A of order 2, three "
       "subgroups: bars 0, 3 times -2, 0. A = C_3: bars 0, 0, 6. A plus sign between the charts and an equals sign "
       "before the last chart, the sum: bars 6, -6, 6, which is 6 times the sign character.")
CLS = ["1", r"(1\,2)", r"(1\,2\,3)"]


@figure("a8-indr-artin", size=(FULL, 2.6), alt=ALT)
def artin(c):
    pw, gap, bw, k = 1.1, 0.3, 0.2, 0.1
    for p, (title, vals, note) in enumerate(PANELS):
        x0 = p * (pw + gap)
        col = "series2" if p == 3 else "series1"
        c.segment((x0, 0), (x0 + pw, 0), color="muted", width=0.5)
        for j, v in enumerate(vals):
            xc = x0 + 0.18 + 0.37 * j
            if v:
                c.polygon([(xc - bw / 2, 0), (xc + bw / 2, 0), (xc + bw / 2, k * v), (xc - bw / 2, k * v)],
                          fill=f"{col}!35", color=col, width=0.5)
                c.label((xc, k * v), note if note and v < 0 else f"{v:g}", pos="above" if v > 0 else "below",
                        size="scriptsize")
            c.label((xc, -0.95), CLS[j], pos="center", size="tiny")
        c.label((x0 + pw / 2, 0.98), title, pos="center", size="scriptsize")
        if p < 3:
            c.label((x0 + pw + gap / 2, 0), "+" if p < 2 else "=", pos="center", size="scriptsize")
