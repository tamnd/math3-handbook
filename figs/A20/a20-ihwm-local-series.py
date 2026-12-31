"""A20, Chapter 6, fig:ihwm-local-series. The degrees (a, b) with a, b <= 2 of the Verma module M(Lambda_0) of affine
sl2, drawn at (a, b), with K(a, b) = dim M(Lambda_0)_{Lambda_0 - a alpha_0 - b alpha_1}, the number of ways to write
a alpha_0 + b alpha_1 as a sum of positive roots (each root m alpha_1 + n delta has multiplicity 1 here). The factors of
the local series for lambda = Lambda_0 - 2 delta are L(Lambda_0), L(Lambda_0 - alpha_1) and L(Lambda_0 - 2 alpha_0),
with tops at (0, 0), (0, 1) and (2, 0). Checked: in each degree K(a, b) is the sum of the dimensions of the factors."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
import itertools  # noqa: E402

A = ((2, -2), (-2, 2))          # A_1^(1), indices 0 and 1


def lmodule(A, lam, box):
    """dim L(Lambda)_{Lambda - beta} for 0 <= beta <= box, with <Lambda, alpha_i^vee> = lam[i].

    A vector of weight Lambda - beta (beta != 0) is stored by the coordinates of its images under the e_i.
    The space is spanned by f_j b, b in the space beta - alpha_j, and e_i f_j = f_j e_i + delta_ij alpha_i^vee.
    """
    n = len(A)
    pts = sorted(itertools.product(*[range(b + 1) for b in box]), key=sum)
    E, F, D = {}, {}, {}

    def sub(b, k):
        c = list(b)
        c[k] -= 1
        return tuple(c)

    for b in pts:
        if sum(b) == 0:
            D[b] = 1
            continue
        segs, length = {}, 0
        for i in range(n):
            if b[i] > 0:
                segs[i] = length
                length += D[sub(b, i)]
        cands, imgs = [], []
        for j in range(n):
            if b[j] == 0:
                continue
            bj = sub(b, j)
            for p in range(D[bj]):
                img = [Fraction(0)] * length
                for i in segs:
                    bi = sub(b, i)
                    bij = sub(bi, j)
                    if min(bij) >= 0:
                        u = [E[bj, i][r][p] for r in range(D[bij])]
                        fj = F[bi, j]
                        for r in range(D[bi]):
                            img[segs[i] + r] += sum(fj[r][q] * u[q] for q in range(len(u)))
                    if i == j:
                        c = lam[i] - sum(b[k] * A[i][k] for k in range(n)) + A[i][j]
                        img[segs[i] + p] += c
                cands.append((j, p))
                imgs.append(img)
        ech, basis, coords = [], [], []
        nc = len(cands)
        for img in imgs:
            r = list(img)
            x = [Fraction(0)] * nc
            for vec, combo, piv in ech:
                if r[piv] != 0:
                    f = r[piv] / vec[piv]
                    r = [a - f * c for a, c in zip(r, vec)]
                    x = [a + f * c for a, c in zip(x, combo)]
            piv = next((k for k, a in enumerate(r) if a != 0), None)
            if piv is None:
                coords.append(x)
                continue
            d = len(basis)
            basis.append(len(coords))
            combo = [-a for a in x]
            combo[d] += 1
            ech.append((r, combo, piv))
            y = [Fraction(0)] * nc
            y[d] = Fraction(1)
            coords.append(y)
        d = len(basis)
        D[b] = d
        for j in range(n):
            if b[j] > 0:
                F[b, j] = [[Fraction(0)] * D[sub(b, j)] for _ in range(d)]
        for c, (j, p) in enumerate(cands):
            for r in range(d):
                F[b, j][r][p] = coords[c][r]
        for i in segs:
            t = D[sub(b, i)]
            E[b, i] = [[imgs[c][segs[i] + r] for c in basis] for r in range(t)]
    return D


B = 2
ROOTS = sorted({(n, n + 1) for n in range(B + 1)} | {(n + 1, n) for n in range(B)} | {(n, n) for n in range(1, B + 1)})


def kostant(b, k=0):
    if b == (0, 0):
        return 1
    if k == len(ROOTS):
        return 0
    r, t, c = ROOTS[k], 0, 0
    while c * r[0] <= b[0] and c * r[1] <= b[1]:
        t += kostant((b[0] - c * r[0], b[1] - c * r[1]), k + 1)
        c += 1
    return t


DEG = [(a, b) for a in range(B + 1) for b in range(B + 1)]
K = {d: kostant(d) for d in DEG}
TOPS = [((0, 0), r"L(\Lambda_0)"), ((0, 1), r"L(\Lambda_0 - \alpha_1)"), ((2, 0), r"L(\Lambda_0 - 2\alpha_0)")]


def pairing(t):
    """<Lambda_0 - t_0 alpha_0 - t_1 alpha_1, alpha_i^vee> for i = 0, 1."""
    return tuple((1 if i == 0 else 0) - sum(A[i][k] * t[k] for k in range(2)) for i in range(2))


FACT = {t: lmodule(A, pairing(t), (B - t[0], B - t[1])) for t, _ in TOPS}
for d in DEG:
    s = sum(FACT[t].get((d[0] - t[0], d[1] - t[1]), 0) for t, _ in TOPS if d[0] >= t[0] and d[1] >= t[1])
    assert s == K[d], (d, s, K[d])
assert K[2, 2] == 6 and [FACT[t][(2 - t[0], 2 - t[1])] for t, _ in TOPS] == [2, 3, 1]

ALT = ("A 3 by 3 grid of dots at (a, b) with a, b from 0 to 2, each with a number: in the row b = 0 the numbers "
       "%s; in the row b = 1 %s; in the row b = 2 %s. Squares mark (0, 0), (0, 1) and (2, 0), labelled L(Lambda_0), "
       "L(Lambda_0 - alpha_1) and L(Lambda_0 - 2 alpha_0)." % tuple(", ".join(str(K[a, b]) for a in range(B + 1))
                                                              for b in range(B + 1)))


@figure("a20-ihwm-local-series", size=(4.2, 2.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-2.3, 3.2, -0.8, 2.7)
    c.segment((-0.2, 0), (2.6, 0), color="muted", width=0.5)
    c.segment((0, -0.3), (0, 2.5), color="muted", width=0.5)
    c.label((2.6, 0), "a", pos="right", size="footnotesize")
    c.label((0, 2.5), "b", pos="above", size="footnotesize")
    for (a, b) in DEG:
        c.point((a, b), r=1.6)
        c.label((a, b), str(K[a, b]), pos="above right", size="scriptsize", gap=7.0)
    for (t, name) in TOPS:
        d = 0.13
        c.polygon([(t[0] - d, t[1] - d), (t[0] + d, t[1] - d), (t[0] + d, t[1] + d), (t[0] - d, t[1] + d)],
                  color="accent", width=0.8)
        if t[0] == 0:
            c.label((t[0] - 0.25, t[1]), name, pos="left", size="scriptsize", color="accent")
        else:
            c.label((t[0], t[1] - 0.2), name, pos="below", size="scriptsize", color="accent")
