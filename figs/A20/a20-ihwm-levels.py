"""A20, Chapter 6, fig:ihwm-levels. The weights Lambda + x alpha_1 - n delta with n <= 4 of three modules L(Lambda) of
affine sl2, at the points (x, -n), with their multiplicities: Lambda = Lambda_0 (level 1), 2 Lambda_0 and
Lambda_0 + Lambda_1 (level 2), with Lambda_1 = Lambda_0 + alpha_1 / 2. The degree (a, b) is the point x = a - b, n = a.
With the normalized form, |k Lambda_0 + y alpha_1 - n delta|^2 = 2y^2 - 2kn, and the curve is |lambda|^2 = |Lambda|^2:
n = x^2, n = x^2 / 2 and n = (x^2 + x) / 2. Checked: every weight lies on or under the curve, the weights on the curve
are exactly the points of the orbit W Lambda in the window, and r_1 keeps the multiplicities."""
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
MODS = [("\\Lambda_0", (1, 0), 1, Fraction(0)), ("2\\Lambda_0", (2, 0), 2, Fraction(0)),
        ("\\Lambda_0 + \\Lambda_1", (1, 1), 2, Fraction(1, 2))]


def norm(k, y, n):
    return 2 * y * y - 2 * k * n


DATA = []
for name, lam, k, y0 in MODS:
    D = lmodule(A, lam, (N, N + 4))
    mult = {(a - b, a): d for (a, b), d in D.items() if d and a <= N}
    top = norm(k, y0, 0)
    assert all(norm(k, y0 + x, n) <= top for (x, n) in mult)
    orbit = {(Fraction(0), 0)}
    for _ in range(6):
        orbit |= {(-2 * y0 - x, n) for (x, n) in orbit}                       # r_1
        orbit |= {(k - 2 * y0 - x, n + k - 2 * y0 - 2 * x) for (x, n) in orbit}  # r_0
    on = {p for p in mult if norm(k, y0 + p[0], p[1]) == top}
    assert on == {(int(x), n) for (x, n) in orbit if n <= N}, (name, on)
    assert all(mult[x, n] == mult.get((int(-2 * y0) - x, n)) for (x, n) in mult)
    DATA.append((name, k, y0, mult))
assert [DATA[1][3][0, n] for n in range(5)] == [1, 1, 3, 5, 10]
assert [DATA[2][3][0, n] for n in range(5)] == [1, 2, 4, 8, 14]

ALT = ("Three panels of dots at (x, -n) for n from 0 to 4, each dot with its multiplicity, under a curve that opens "
       "downward. Left, L(Lambda_0): rows 1; 1, 1, 1; 1, 2, 1; 2, 3, 2; 1, 3, 5, 3, 1. Middle, L(2 Lambda_0): wider, "
       "with 1, 1, 3, 5, 10 down the middle column. Right, L(Lambda_0 + Lambda_1): symmetric about x = -1/2, with "
       "1, 2, 4, 8, 14 down the column x = 0.")


@figure("a20-ihwm-levels", size=(FULL, 2.5), panels=3, aspect="auto", alt=ALT)
def draw(*cs):
    for c, (name, k, y0, mult) in zip(cs, DATA):
        c.view(-3.5, 3.0, -4.7, 0.9)
        top = norm(k, y0, 0)
        pts = []
        for s in range(-80, 81):
            x = s / 25
            n = (2 * (float(y0) + x) ** 2 - float(top)) / (2 * k)
            if -0.2 <= n <= 4.4:
                pts.append((x, -n))
        c.curve(pts, color="accent", width=0.8)
        for (x, n), d in sorted(mult.items()):
            c.point((x, -n), r=1.5)
            c.label((x, -n), str(d), pos="above right", size="scriptsize", halo=True)
        c.label((-3.3, 0.6), "L(%s)" % name, pos="right", size="scriptsize")
