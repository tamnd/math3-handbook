"""A20, Chapter 6, fig:ihwm-strings. The weights Lambda_0 + m alpha_1 - n delta of L(Lambda_0) for affine sl2 with
n <= 4, at the points (m, -n), with their multiplicities. Left: a segment joins lambda and lambda - alpha_1 when both are
weights (the alpha_1-strings, horizontal). Right: a segment joins lambda and lambda - alpha_0 = lambda + alpha_1 - delta
when both are weights (the alpha_0-strings, in the direction (1, -1)). Checked: r_1 (m, n) = (-m, n) and
r_0 (m, n) = (1 - m, n + 1 - 2m) keep the multiplicities wherever both points have n <= 4."""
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
D = lmodule(A, (1, 0), (N + 1, N + 3))
MULT = {}
for (a, b), d in D.items():
    if d and a <= N:
        MULT[a - b, a] = d
for (m, n), d in MULT.items():
    for (p, q) in ((-m, n), (1 - m, n + 1 - 2 * m)):
        if q <= N:
            assert MULT.get((p, q)) == d
S1 = [((m, n), (m - 1, n)) for (m, n) in MULT if (m - 1, n) in MULT]
S0 = [((m, n), (m + 1, n + 1)) for (m, n) in MULT if (m + 1, n + 1) in MULT]
assert len(S1) == 10 and ((0, 0), (1, 1)) in S0 and ((1, 1), (2, 2)) not in S0

ALT = ("Two panels with the same dots at (m, -n), n from 0 to 4, each with its multiplicity: 1; 1, 1, 1; 1, 2, 1; "
       "2, 3, 2; 1, 3, 5, 3, 1. Left: horizontal segments join the dots of each row. Right: segments go down and to "
       "the right, joining each dot to the dot one step right and one row down when that dot exists.")


def base(c):
    c.view(-2.8, 2.8, -4.6, 0.5)
    for (m, n), d in sorted(MULT.items()):
        c.point((m, -n), r=1.7)
        c.label((m, -n), str(d), pos="above right", size="scriptsize", halo=True)


@figure("a20-ihwm-strings", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for (p, q) in S1:
        a.segment((p[0], -p[1]), (q[0], -q[1]), color="accent", width=0.9)
    for (p, q) in S0:
        b.segment((p[0], -p[1]), (q[0], -q[1]), color="accent", width=0.9)
    base(a)
    base(b)
    a.label((-2.5, 0.2), r"\alpha_1", pos="right", size="footnotesize")
    b.label((-2.5, 0.2), r"\alpha_0", pos="right", size="footnotesize")
