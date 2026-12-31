"""A20, Chapter 6, fig:ihwm-opening. The weights Lambda_0 + m alpha_1 - n delta of L(Lambda_0) for affine sl2 with
n <= 4, at the points (m, -n), with their multiplicities, under the parabola n = m^2. The module is computed degree by
degree: a vector of a weight below Lambda_0 is zero exactly when all e_i kill it. Checked: the weights are exactly the
points with n >= m^2, the multiplicities on m = 0 are 1, 1, 2, 3, 5, and each row is symmetric under m -> -m."""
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


N = 4
D = lmodule(A, (1, 0), (N, N + 2))
MULT = {}
for (a, b), d in D.items():
    if d and a <= N:
        MULT[a - b, a] = d                      # Lambda_0 - a alpha_0 - b alpha_1 = Lambda_0 + (a - b) alpha_1 - a delta
assert set(MULT) == {(m, n) for n in range(N + 1) for m in range(-2, 3) if n >= m * m}
assert [MULT[0, n] for n in range(N + 1)] == [1, 1, 2, 3, 5]
assert all(MULT[m, n] == MULT[-m, n] for (m, n) in MULT)

ALT = ("Dots at the points (m, -n) for n from 0 to 4 under a parabola that opens downward from the origin. Each dot "
       "carries its multiplicity. Row n = 0: one dot at m = 0 with 1. Row 1: m = -1, 0, 1 with 1, 1, 1. Row 2: 1, 2, 1. "
       "Row 3: 2, 3, 2. Row 4: m = -2 to 2 with 1, 3, 5, 3, 1.")


@figure("a20-ihwm-opening", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-3.3, 3.3, -4.7, 0.7)
    c.curve([(x / 20, -(x / 20) ** 2) for x in range(-44, 45)], color="accent", width=0.8)
    for n in range(N + 1):
        c.label((-3.0, -n), "n = %d" % n, pos="center", size="scriptsize", color="muted")
    for m in range(-2, 3):
        c.label((m, 0.45), "m = %d" % m, pos="center", size="scriptsize", color="muted")
    for (m, n), d in sorted(MULT.items()):
        c.point((m, -n), r=1.8)
        c.label((m, -n), str(d), pos="right", size="scriptsize", halo=True)
