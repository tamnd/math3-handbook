"""C9, Chapter 10, fig:latw-lll. The Gram-Schmidt profile of a basis of rank 10 before and after LLL.

The basis: a random 10 x 10 matrix G with entries in {-3, ..., 3} (seed 10), then 60 random row operations
b_i <- b_i + c b_j with c in {-9, ..., 9}, which keep the lattice and make the basis bad. The program runs LLL with
delta = 3/4 in exact rational arithmetic, as in the Go listing of Section 10.3, and asserts: the product of the
squared Gram-Schmidt lengths is (det L)^2 before and after; after LLL every |mu_ij| <= 1/2 and the Lovasz condition
holds, so each |b_{i+1}^*|^2 >= |b_i^*|^2 / 2; before, the values span more than 20 orders of magnitude.
"""

import random
from fractions import Fraction
from math import log10, prod

from mhb.figlib import figure, style

N = 10


def gram_schmidt(b):
    star, mu, bb = [], [[Fraction(0)] * len(b) for _ in b], []
    for i, row in enumerate(b):
        v = [Fraction(x) for x in row]
        for j in range(i):
            mu[i][j] = sum(Fraction(x) * y for x, y in zip(row, star[j])) / bb[j]
            v = [a - mu[i][j] * s for a, s in zip(v, star[j])]
        star.append(v)
        bb.append(sum(x * x for x in v))
    return mu, bb


def lll(b, delta=Fraction(3, 4)):
    b = [r[:] for r in b]
    mu, bb = gram_schmidt(b)
    k = 1
    while k < len(b):
        for j in range(k - 1, -1, -1):
            c = round(mu[k][j])
            if c:
                b[k] = [x - c * y for x, y in zip(b[k], b[j])]
                mu, bb = gram_schmidt(b)
        if bb[k] >= (delta - mu[k][k - 1] ** 2) * bb[k - 1]:
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            mu, bb = gram_schmidt(b)
            k = max(k - 1, 1)
    return b


rng = random.Random(10)
while True:
    G = [[rng.randint(-3, 3) for _ in range(N)] for _ in range(N)]
    if all(x != 0 for x in gram_schmidt(G)[1]):
        break
B = [r[:] for r in G]
for _ in range(60):
    i, j = rng.sample(range(N), 2)
    c = rng.randint(-9, 9)
    B[i] = [x + c * y for x, y in zip(B[i], B[j])]
_, BEFORE = gram_schmidt(B)
RED = lll(B)
MU, AFTER = gram_schmidt(RED)
assert prod(BEFORE) == prod(AFTER) == prod(gram_schmidt(G)[1])
assert all(abs(MU[k][j]) <= Fraction(1, 2) for k in range(N) for j in range(k))
assert all(AFTER[k] >= (Fraction(3, 4) - MU[k][k - 1] ** 2) * AFTER[k - 1] for k in range(1, N))
assert all(AFTER[k] >= AFTER[k - 1] / 2 for k in range(1, N))
LB = [log10(x) for x in BEFORE]
LA = [log10(x) for x in AFTER]
assert LB[0] - LB[-1] > 20 and max(LA) - min(LA) < 1

ALT = ("Ten values on a logarithmic scale for each of two bases. The dark points, before LLL, start near 10 to the "
       "11 and fall, with ups and downs, to near 10 to the minus 10. The accent points, after LLL, lie on a nearly "
       "flat line between 10 and 30.")


@figure("c9-latw-lll", size=(4.6, 2.5), aspect="auto", alt=ALT)
def profile(c):
    c.axes(0.5, 10.6, -11, 12, xlabel="i", ylabel=r"\lvert b_i^* \rvert^2", xticks=range(1, 11),
           yticks=(-10, -5, 0, 5, 10), yticklabels=("10^{-10}", "10^{-5}", "1", "10^{5}", "10^{10}"),
           origin=(0.5, -11), zero="", over=0.3)
    for y in (-10, -5, 0, 5, 10):
        c.segment((0.5, y), (10.6, y), color="light", width=style.GRID)
    pb = [(i + 1, y) for i, y in enumerate(LB)]
    pa = [(i + 1, y) for i, y in enumerate(LA)]
    c.path(pb, color="ink", width=style.CTRL)
    c.path(pa, color="accent", width=style.VECTOR)
    for p in pb:
        c.point(p, color="ink", r=1.8)
    for p in pa:
        c.point(p, color="accent", r=1.8)
    c.text(pb[1], "before LLL", pos="right", size="footnotesize", halo=True, gap=5)
    c.text(pa[-1], "after LLL", pos="above", color="accent", size="footnotesize", halo=True, gap=5)
