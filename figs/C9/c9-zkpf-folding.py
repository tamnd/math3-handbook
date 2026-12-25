"""C9, Chapter 9, fig:zkpf-folding. The vectors of the inner-product argument folded from length 8 to length 1.

The program repeats IPAProve of examples/C9/zkproofs/ipa.go in the running group (P = 2039, q = 1019, g = 4): the
generators are the squares of the primes 2, ..., 19 (g), 23, ..., 53 (h) and 59 (u); a = (1, ..., 8) and
b = (8, ..., 1). Each challenge is x = (H(P, L, R) mod (q - 1)) + 1, where H is the first 8 bytes of SHA-256 of the
three numbers as big-endian 64-bit words, reduced modulo q. It asserts the numbers of the test and of the text:
<a, b> = 120, P = 988, L = (575, 1863, 81), R = (1022, 745, 1435), the challenges 516, 467 and 91, the end values
a = b = 753, and that the verifier's check holds.
"""

import hashlib

from mhb.figlib import figure, style, tint

PP, Q = 2039, 1019
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
SQ = [p * p % PP for p in PRIMES]
G0, H0, U = SQ[:8], SQ[8:16], SQ[16]
assert G0 == [4, 9, 25, 49, 121, 169, 289, 361] and U == 1442


def ex(b, e):
    return pow(b, e % Q, PP)


def mul(*xs):
    r = 1
    for x in xs:
        r = r * x % PP
    return r


def multi(gs, xs):
    return mul(*[ex(g, x) for g, x in zip(gs, xs)])


def inner(a, b):
    return sum(x * y for x, y in zip(a, b)) % Q


def challenge(*xs):
    d = hashlib.sha256(b"".join(x.to_bytes(8, "big") for x in xs)).digest()
    return int.from_bytes(d[:8], "big") % Q % (Q - 1) + 1


A0 = list(range(1, 9))
B0 = list(range(8, 0, -1))
assert inner(A0, B0) == 120
P0 = mul(multi(G0, A0), multi(H0, B0), ex(U, inner(A0, B0)))
assert P0 == 988

LEVELS = [(A0, B0)]
LS, RS, XS = [], [], []
g, h, a, b, p = G0, H0, A0, B0, P0
while len(a) > 1:
    n = len(a) // 2
    aL, aR, bL, bR, gL, gR, hL, hR = a[:n], a[n:], b[:n], b[n:], g[:n], g[n:], h[:n], h[n:]
    L = mul(multi(gR, aL), multi(hL, bR), ex(U, inner(aL, bR)))
    R = mul(multi(gL, aR), multi(hR, bL), ex(U, inner(aR, bL)))
    x = challenge(p, L, R)
    xi = pow(x, -1, Q)
    g = [mul(ex(gL[i], xi), ex(gR[i], x)) for i in range(n)]
    h = [mul(ex(hL[i], x), ex(hR[i], xi)) for i in range(n)]
    a = [(aL[i] * x + aR[i] * xi) % Q for i in range(n)]
    b = [(bL[i] * xi + bR[i] * x) % Q for i in range(n)]
    p = mul(ex(L, x * x), p, ex(R, xi * xi))
    assert p == mul(multi(g, a), multi(h, b), ex(U, inner(a, b)))
    LS.append(L)
    RS.append(R)
    XS.append(x)
    LEVELS.append((a, b))
assert LS == [575, 1863, 81] and RS == [1022, 745, 1435] and XS == [516, 467, 91]
assert a == b == [753] and p == mul(ex(g[0], 753), ex(h[0], 753), ex(U, 753 * 753))
assert len(LS) + len(RS) == 6

ALT = ("Four rows of boxes. The top row holds the vector a = (1, 2, ..., 8) of length 8. Below it are rows of length 4, "
       "2 and 1, each made from the row above with one challenge: 516, then 467, then 91. The last box holds 753. At "
       "each step the prover sends two numbers L and R, shown at the right: (575, 1022), (1863, 745), (81, 1435).")


@figure("c9-zkpf-folding", size=(5.3, 2.3), aspect="auto", alt=ALT)
def folding(c):
    c.view(-1.2, 10.6, -0.6, 4.3)
    w = 0.92
    for row, (va, _) in enumerate(LEVELS):
        y = 3.6 - 1.15 * row
        n = len(va)
        x0 = 4.0 - n * w / 2
        for i, v in enumerate(va):
            fill = tint("accent", 0.8) if i < n // 2 else "white"
            if n == 1:
                fill = tint("accent", 0.6)
            c.polygon([(x0 + i * w, y - 0.32), (x0 + (i + 1) * w, y - 0.32), (x0 + (i + 1) * w, y + 0.32),
                       (x0 + i * w, y + 0.32)], fill=fill, color="accent", width=style.CTRL)
            c.label((x0 + (i + 0.5) * w, y), str(v), pos="center", size="footnotesize")
        c.label((-0.3, y), f"n = {n}", pos="left", size="footnotesize")
        if row < 3:
            c.arrow((4.0, y - 0.38), (4.0, y - 0.77), width=style.CTRL)
            c.label((4.05, y - 0.575), f"x = {XS[row]}", pos="right", size="scriptsize", gap=3)
            c.label((8.4, y - 0.575), f"L = {LS[row]},\\ R = {RS[row]}", pos="right", size="footnotesize")
