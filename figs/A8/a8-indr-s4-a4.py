"""A8, Chapter 5, fig:indr-s4-a4. The restrictions of the irreducible characters of S_4 to A_4.

The program builds S_4 as permutations of {1, 2, 3, 4}, its five irreducible characters 1, sgn, chi_2, chi_3 and
chi_3' = sgn chi_3 from their values on the cycle types, and A_4 with 1, lambda, its conjugate and psi = 3, -1, 0, 0.
Here lambda is w at the 3-cycles of the class of (1 2 3) in A_4. It checks that both lists are orthonormal, computes
every <Res chi, psi> over A_4 and every <chi, Ind psi> over S_4, checks that they agree and are 0 or 1, and draws an
edge for each 1.
"""

import cmath
import itertools

from mhb.figlib import FULL, figure

W = cmath.exp(2j * cmath.pi / 3)
G = list(itertools.permutations((1, 2, 3, 4)))


def mul(a, b):
    return tuple(a[b[i] - 1] for i in range(4))


def inv(a):
    return next(b for b in G if mul(a, b) == (1, 2, 3, 4))


def ctype(a):
    seen, out = set(), []
    for i in range(1, 5):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = a[j - 1]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


VAL = {(1, 1, 1, 1): 0, (2, 1, 1): 1, (2, 2): 2, (3, 1): 3, (4,): 4}
ROWS = {"1": (1, 1, 1, 1, 1), r"\operatorname{sgn}": (1, -1, 1, 1, -1), r"\chi_2": (2, 0, 2, -1, 0),
        r"\chi_3": (3, 1, -1, 0, -1), r"\chi_3'": (3, -1, -1, 0, 1)}
IRR_G = {k: (lambda v: lambda g: v[VAL[ctype(g)]])(v) for k, v in ROWS.items()}
A4 = [g for g in G if ctype(g) in ((1, 1, 1, 1), (2, 2), (3, 1))]
T = (2, 3, 1, 4)
CL = {mul(mul(x, T), inv(x)) for x in A4}
assert len(CL) == 4


def lam(h, k):
    if ctype(h) != (3, 1):
        return 1
    return W ** k if h in CL else W ** (2 * k)


IRR_H = {"1": lambda h: 1, r"\lambda": lambda h: lam(h, 1), r"\bar\lambda": lambda h: lam(h, 2),
         r"\psi": lambda h: {(1, 1, 1, 1): 3, (2, 2): -1, (3, 1): 0}[ctype(h)]}


def inner(f, g, grp):
    return sum(f(x) * complex(g(x)).conjugate() for x in grp) / len(grp)


for d, grp in ((IRR_G, G), (IRR_H, A4)):
    for a in d:
        for b in d:
            assert abs(inner(d[a], d[b], grp) - (a == b)) < 1e-9


def ind(psi, g):
    return sum(psi(mul(mul(inv(x), g), x)) for x in G if mul(mul(inv(x), g), x) in A4) / 12


EDGES = []
for a, chi in IRR_G.items():
    for b, psi in IRR_H.items():
        res = inner(chi, psi, A4)
        assert abs(res - inner(chi, lambda g: ind(psi, g), G)) < 1e-9
        m = round(res.real)
        assert abs(res - m) < 1e-9 and m in (0, 1)
        if m:
            EDGES.append((a, b))
assert len(EDGES) == 6

ALT = ("Two rows of labeled dots. Top row, the characters of S 4: 1, sgn, chi 2, chi 3, chi 3 prime. Bottom row, the "
       "characters of A 4: 1, lambda, lambda bar, psi. Lines join 1 and sgn to 1, chi 2 to lambda and to lambda bar, "
       "and chi 3 and chi 3 prime to psi.")


@figure("a8-indr-s4-a4", size=(0.85 * FULL, 1.5), alt=ALT)
def s4_a4(c):
    xg = {a: 1.4 * k for k, a in enumerate(IRR_G)}
    xh = {b: 0.35 + 1.75 * k for k, b in enumerate(IRR_H)}
    for (a, b) in EDGES:
        c.segment((xg[a], 1.0), (xh[b], 0.0), color="accent", width=0.9)
    for a, x in xg.items():
        c.point((x, 1.0), label=a, pos="above", size="footnotesize")
    for b, x in xh.items():
        c.point((x, 0.0), label=b, pos="below", size="footnotesize")
    c.text((-0.9, 1.0), "S_4", size="footnotesize", math=True)
    c.text((-0.9, 0.0), "A_4", size="footnotesize", math=True)
