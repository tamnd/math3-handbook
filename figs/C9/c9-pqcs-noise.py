"""C9, Chapter 11, fig:pqcs-noise. The law of one coefficient of the noise of ML-KEM-768, on a logarithmic scale.

The noise is N = e y^T - s (e_1 + c_u)^T + e_2 + c_v (eq:pqcs-noise) with k = 3, n = 256, q = 3329, eta_1 = eta_2 = 2,
d_u = 10 and d_v = 4. Under the heuristic of Section 11.4, one coefficient of N is a sum of independent parts: k n
products of two values of B_2, k n products of a value of B_2 with a value of B_2 + c_u, one value of B_2 and one
value of c_v. Here c_u and c_v have the law of Decompress_d(Compress_d(x)) - x for uniform x in Z_q, computed exactly
from the integer formulas of eq:pqcs-compress. The program convolves these laws with exact integer supports.

It asserts: Decompress_1(1) = 1665; the bit 0 decodes exactly for N in [-832, 832] and the bit 1 for N in
[-832, 831]; the rounding errors lie in [-2, 2] for d_u = 10 and in [-104, 104] for d_v = 4; the law sums to 1; and
256 Pr[|N_i| >= 832] = 2^-164.81, which rounds to the value 2^-164.8 of Table 1 of FIPS 203.
"""

import math
from math import comb

import numpy as np

from mhb.figlib import figure, style, tint

Q, N, K, ETA1, ETA2, DU, DV = 3329, 256, 3, 2, 2, 10, 4


def compress(x, d):
    return ((2 ** (d + 1) * x + Q) // (2 * Q)) % 2 ** d


def decompress(y, d):
    return (2 * Q * y + 2 ** d) // 2 ** (d + 1)


def centred(x):
    x %= Q
    return x - Q if x > Q // 2 else x


def cbd(eta):
    return {x: comb(2 * eta, eta + x) / 4 ** eta for x in range(-eta, eta + 1)}


def rounding(d):
    law = {}
    for x in range(Q):
        c = centred(decompress(compress(x, d), d) - x)
        law[c] = law.get(c, 0) + 1 / Q
    return law


def combine(l1, l2, op):
    law = {}
    for a, pa in l1.items():
        for b, pb in l2.items():
            law[op(a, b)] = law.get(op(a, b), 0) + pa * pb
    return law


def array(law):
    lo = min(law)
    a = np.zeros(max(law) - lo + 1)
    for x, p in law.items():
        a[x - lo] += p
    return lo, a


def conv(x, y):
    return x[0] + y[0], np.convolve(x[1], y[1])


def power(x, m):
    r = (0, np.array([1.0]))
    while m:
        if m & 1:
            r = conv(r, x)
        x = conv(x, x)
        m >>= 1
    return r


def decodes(bit, e):
    return compress((decompress(bit, 1) + e) % Q, 1) == bit


assert decompress(1, 1) == 1665
for bit, (lo, hi) in ((0, (-832, 832)), (1, (-832, 831))):
    assert [e for e in range(-(Q // 2), Q // 2 + 1) if decodes(bit, e)] == list(range(lo, hi + 1))
B1, B2, CU, CV = cbd(ETA1), cbd(ETA2), rounding(DU), rounding(DV)
assert (min(CU), max(CU)) == (-2, 2) and (min(CV), max(CV)) == (-104, 104)
times, plus = (lambda a, b: a * b), (lambda a, b: a + b)
LAW = conv(conv(power(array(combine(B1, B1, times)), K * N),
                power(array(combine(B1, combine(B2, CU, plus), times)), K * N)),
           array(combine(B2, CV, plus)))
LO, P = LAW
XS = np.arange(len(P)) + LO
assert abs(P.sum() - 1) < 1e-9
FAIL = math.log2(N * P[np.abs(XS) >= 832].sum())
assert abs(FAIL - (-164.81)) < 0.005 and round(FAIL, 1) == -164.8

FLOOR, XMAX = -300, 1100
PTS = [(int(x), math.log2(p)) for x, p in zip(XS, P) if abs(x) <= XMAX and p > 0 and math.log2(p) >= FLOOR]
assert PTS[0][0] > -XMAX and PTS[-1][0] < XMAX  # the curve meets the floor inside the window
TOP = max(y for _, y in PTS)
assert -8 < TOP < -7

ALT = ("A curve over the values of the noise from -1100 to 1100, with the logarithm to base 2 of the probability on "
       "the vertical axis from -300 to 0. The curve is highest at 0, near -7.7, and falls like a parabola on both "
       "sides. Dashed vertical lines stand at -832 and 832, where the curve is near -176. The shaded bands outside "
       "these lines show the values that can make the decryption fail. A label under the curve says that 256 times "
       "the probability of these values is 2 to the power -164.8.")


@figure("c9-pqcs-noise", size=(4.8, 2.6), aspect="auto", alt=ALT)
def noise(c):
    c.axes(-XMAX, XMAX, FLOOR, 0, origin=(-XMAX, FLOOR), xlabel="N_i", ylabel=r"\log_2 \Pr",
           xticks=(-1100, -832, 0, 832, 1100), yticks=(-300, -200, -100, 0), over=40, zero="")
    for side in (-1, 1):
        tail = [(x, y) for x, y in PTS if side * x >= 832]
        c.region([(tail[0][0], FLOOR)] + tail + [(tail[-1][0], FLOOR)], color="accent")
        c.segment((side * 832, FLOOR), (side * 832, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.curve(PTS, color="accent")
    c.label((0, TOP), "ML-KEM-768", pos="above", size="footnotesize", math=False, halo=True, gap=4)
    c.label((0, -250), r"256 \Pr[\lvert N_i \rvert \ge 832] = 2^{-164.8}", pos="center", size="scriptsize", halo=True)
