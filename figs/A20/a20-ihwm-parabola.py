"""A20, Chapter 6, fig:ihwm-parabola. The weights Lambda_0 + m alpha_1 - n delta of L(Lambda_0) for affine sl2 with
n <= 8, at the points (m, -n), computed degree by degree as in the chapter. Checked: they are exactly the points with
n >= m^2; the points on the parabola are the images of Lambda_0 under the words r_0 r_1 r_0 ... and r_1 r_0 ...;
each column m is a string lambda - n delta under the maximal weight (m, m^2)."""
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


N = 8
D = lmodule(A, (1, 0), (N, N + 2))
PTS = {(a - b, a) for (a, b), d in D.items() if d and a <= N}
assert PTS == {(m, n) for n in range(N + 1) for m in range(-2, 3) if n >= m * m}
ORBIT = {(0, 0)}
for _ in range(6):
    ORBIT |= {(-m, n) for (m, n) in ORBIT} | {(1 - m, n + 1 - 2 * m) for (m, n) in ORBIT}
TOP = sorted(p for p in ORBIT if p[1] <= N)
assert TOP == [(m, m * m) for m in range(-2, 3)]

ALT = ("A parabola opening downward from the origin, with dots at all lattice points (m, -n) on or under it with n up "
       "to 8. The five dots on the parabola, at m = -2, -1, 0, 1, 2, are larger. A thin vertical line goes down from "
       "each of them.")


@figure("a20-ihwm-parabola", size=(FULL, 2.8), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-3.4, 3.4, -8.6, 0.6)
    c.curve([(x / 20, -(x / 20) ** 2) for x in range(-59, 60)], color="accent", width=0.8)
    for (m, n) in TOP:
        c.segment((m, -n), (m, -N), color="muted", width=0.4)
    for (m, n) in sorted(PTS):
        c.point((m, -n), r=1.3)
    for (m, n) in TOP:
        c.point((m, -n), r=2.4, color="accent")
    c.label((0, 0), r"\Lambda_0", pos="above right", size="scriptsize", halo=True)
    c.label((2.35, -5.52), r"n = m^2", pos="right", size="scriptsize", color="accent")
