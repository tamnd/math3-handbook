"""A8, Chapter 9, fig:ytab-garnir. One straightening step for the tableau 12|43.

The program computes polytabloids as signed sums of tabloids for tableaux of shape (2, 2) and checks the Garnir
relation e_{12|43} = e_{12|34} - e_{13|24}. It checks that 12|34 and 13|24 are standard and that 12|43 has the
descent 4 > 3 in its second row.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def sign(p):
    return (-1) ** sum(1 for a in range(len(p)) for b in range(a + 1, len(p)) if p[a] > p[b])


def poly(t):
    """The polytabloid of a tableau of shape (2, 2) given as rows ((a, b), (c, d))."""
    out = {}
    cols = [(t[0][0], t[1][0]), (t[0][1], t[1][1])]
    for p0, p1 in itertools.product(itertools.permutations(range(2)), repeat=2):
        q = [[cols[0][p0[0]], cols[1][p1[0]]], [cols[0][p0[1]], cols[1][p1[1]]]]
        tab = (frozenset(q[0]), frozenset(q[1]))
        out[tab] = out.get(tab, 0) + sign(p0) * sign(p1)
    return {k: v for k, v in out.items() if v}


def comb(*terms):
    out = {}
    for a, t in terms:
        for k, v in poly(t).items():
            out[k] = out.get(k, 0) + a * v
    return {k: v for k, v in out.items() if v}


T = ((1, 2), (4, 3))
S1, S2 = ((1, 2), (3, 4)), ((1, 3), (2, 4))
assert poly(T) == comb((1, S1), (-1, S2))
assert T[1][0] > T[1][1]
assert all(s[0][0] < s[0][1] and s[1][0] < s[1][1] and s[0][0] < s[1][0] and s[0][1] < s[1][1] for s in (S1, S2))
A, B = {4}, {2, 3}

ALT = ("Three Young tableaux of shape 2 2 in an equation. The first, 1 2 over 4 3, has the boxes of 4, 2 and 3 "
       "tinted; it equals the tableau 1 2 over 3 4 minus the tableau 1 3 over 2 4. Below each tableau is the name "
       "of its polytabloid.")


def tableau(c, x0, rows, b, shade=()):
    for i, row in enumerate(rows):
        for j, a in enumerate(row):
            x, y = x0 + j * b, b - i * b
            fill = tint("accent", 0.75) if a in shade else None
            c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=fill, color="ink", width=0.6)
            c.label((x + b / 2, y - b / 2), str(a), pos="center", size="small")


@figure("a8-ytab-garnir", size=(FULL, 1.2), alt=ALT)
def garnir(c):
    b = 0.5
    tableau(c, 0, T, b, shade=A | B)
    c.label((1.45, 0), "=", pos="center")
    tableau(c, 1.9, S1, b)
    c.label((3.35, 0), "-", pos="center")
    tableau(c, 3.8, S2, b)
    for x0, name in ((0, "12|43"), (1.9, "12|34"), (3.8, "13|24")):
        c.label((x0 + b, -b - 0.1), "e_{" + name + "}", pos="below", size="small")
