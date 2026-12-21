"""A8, Chapter 5, fig:indr-reciprocity. The multiplicities <Res chi, psi> between Irr(S_3) and Irr(C_3).

The program builds S_3 as permutations of {1, 2, 3} with its three irreducible characters 1, sgn and chi = (fixed
points) - 1, and C_3 = <(1 2 3)> with 1, lambda and its conjugate. It computes every <Res chi, psi> over C_3 and every
<chi, Ind psi> over S_3 with the formula of Frobenius, checks that the two tables agree (Frobenius reciprocity), and
draws an edge for each nonzero entry. It checks that each entry is 0 or 1 and that there are four edges.
"""

import cmath
import itertools

from mhb.figlib import FULL, figure

W = cmath.exp(2j * cmath.pi / 3)
G = list(itertools.permutations((1, 2, 3)))


def mul(a, b):
    return tuple(a[b[i] - 1] for i in range(3))


def inv(a):
    return next(b for b in G if mul(a, b) == (1, 2, 3))


def sign(a):
    return 1 if sum(1 for i in range(3) for j in range(i + 1, 3) if a[i] > a[j]) % 2 == 0 else -1


R = (2, 3, 1)
H = {(1, 2, 3): 0, R: 1, mul(R, R): 2}
IRR_G = {"1": lambda g: 1, r"\operatorname{sgn}": sign, r"\chi": lambda g: sum(g[i] == i + 1 for i in range(3)) - 1}
IRR_H = {"1": lambda h: 1, r"\lambda": lambda h: W ** H[h], r"\bar\lambda": lambda h: W ** (2 * H[h])}


def ind(psi, g):
    return sum(psi(mul(mul(inv(x), g), x)) for x in G if mul(mul(inv(x), g), x) in H) / 3


EDGES = {}
for a, chi in IRR_G.items():
    for b, psi in IRR_H.items():
        res = sum(chi(h) * psi(h).conjugate() for h in H) / 3
        rec = sum(chi(g) * complex(ind(psi, g)).conjugate() for g in G) / 6
        assert abs(res - rec) < 1e-9
        m = round(res.real)
        assert abs(res - m) < 1e-9 and m in (0, 1)
        if m:
            EDGES[(a, b)] = m
assert len(EDGES) == 4

ALT = ("Two rows of labeled dots. Top row, the characters of S 3: 1, sgn, chi. Bottom row, the characters of C 3: 1, "
       "lambda, lambda bar. Lines join 1 to 1, sgn to 1, chi to lambda and chi to lambda bar.")


@figure("a8-indr-reciprocity", size=(0.75 * FULL, 1.5), alt=ALT)
def reciprocity(c):
    xg = {a: 1.6 * k for k, a in enumerate(IRR_G)}
    xh = {b: 1.6 * k for k, b in enumerate(IRR_H)}
    for (a, b) in EDGES:
        c.segment((xg[a], 1.0), (xh[b], 0.0), color="accent", width=0.9)
    for a, x in xg.items():
        c.point((x, 1.0), label=a, pos="above", size="footnotesize")
    for b, x in xh.items():
        c.point((x, 0.0), label=b, pos="below", size="footnotesize")
    c.text((-0.9, 1.0), "S_3", size="footnotesize", math=True)
    c.text((-0.9, 0.0), "C_3", size="footnotesize", math=True)
