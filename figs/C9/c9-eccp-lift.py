"""C9, Chapter 7, fig:eccp-lift. The lift attack on the anomalous curve y^2 = x^3 + 5x + 33 over F_1019.

The program counts the 1019 points, takes P = (2, 207) and Q = 700P = (505, 839), lifts both with coordinates in
[0, 1019) to the curve y^2 = x^3 + Ax + B modulo 1019^2 through the two lifts, computes S = 1018 P and T = 1018 Q
there, and asserts t(pP)/p = 364 and t(pQ)/p = 50 modulo 1019, with 50/364 = 700. The picture is a scheme: the
group of the lifted curve, the kernel E(p) of reduction and the smaller subgroup E(p^2).
"""

from mhb.figlib import figure, style

p, a, b = 1019, 5, 33
m = p * p


def sqrt(r):
    s = pow(r % p, (p + 1) // 4, p)
    return s if s * s % p == r % p else None


def add(P1, P2, mod, A):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    (x1, y1), (x2, y2) = P1, P2
    if (x1 - x2) % mod == 0 and (y1 + y2) % mod == 0:
        return None
    if (x1 - x2) % mod == 0:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, mod) % mod
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, mod) % mod
    x3 = (lam * lam - x1 - x2) % mod
    return (x3, (lam * (x1 - x3) - y1) % mod)


def mul(k, P1, mod, A):
    R = None
    for bit in bin(k)[2:]:
        R = add(R, R, mod, A)
        if bit == "1":
            R = add(R, P1, mod, A)
    return R


count = 1 + sum((1 if sqrt(x ** 3 + a * x + b) == 0 else 2) for x in range(p) if sqrt(x ** 3 + a * x + b) is not None)
assert count == 1019
P = (2, 207)
Q = mul(700, P, p, a)
assert Q == (505, 839)
A = ((P[1] ** 2 - P[0] ** 3) - (Q[1] ** 2 - Q[0] ** 3)) * pow(P[0] - Q[0], -1, m) % m
B = (P[1] ** 2 - P[0] ** 3 - A * P[0]) % m
assert (A, B) == (63183, 954836) and A % p == a and B % p == b


def psi(R):
    S = mul(p - 1, R, m, A)
    num = (S[0] - R[0]) % m
    assert num % p == 0
    return num // p * pow(R[1] - S[1], -1, p) % p


assert (psi(P), psi(Q)) == (364, 50) and 50 * pow(364, -1, p) % p == 700

ALT = ("On the left a box for the curve over F_1019 with the points P, Q and O. An arrow labelled reduction points to "
       "it from a large box for the lifted curve. Inside the large box sits a box for the kernel E(p), and inside "
       "that a small box for E(p^2). Arrows labelled times p go from P to pP and from Q to pQ, which lie in E(p) "
       "but not in E(p^2), with t/p equal to 364 and 50. The point p(Q - 700P) lies in E(p^2).")


@figure("c9-eccp-lift", size=(4.8, 2.7), alt=ALT)
def lift(c):
    c.view(-0.2, 10.2, -0.9, 6.2)
    c.rounded_rect(0, 1, 3, 5.4, 0.3, color="muted", width=style.CTRL)
    c.label((1.5, 4.95), r"\tilde E(\mathbb{F}_{1019})", size="footnotesize")
    c.point((0.9, 4.0), r"\tilde P", pos="right")
    c.point((1.4, 2.9), r"\tilde Q", pos="right")
    c.point((1.5, 1.7), r"O", pos="right", color="accent")
    c.rounded_rect(4.4, 0.2, 10, 5.8, 0.3, color="muted", width=style.CTRL)
    c.text((5.6, 5.4), "lifted curve", size="footnotesize")
    c.rounded_rect(6.6, 0.5, 9.8, 4.3, 0.3, color="accent", width=style.CTRL)
    c.label((7.2, 3.95), r"E(p)", color="accent", size="footnotesize")
    c.rounded_rect(7.8, 0.7, 9.7, 2.1, 0.25, color="accent", width=style.CTRL, dash="dashed")
    c.label((8.9, 1.8), r"E(p^2)", color="accent", size="footnotesize")
    c.point((5.0, 4.4), r"P", pos="left")
    c.point((5.0, 2.6), r"Q", pos="left")
    c.point((7.6, 3.3), r"pP", pos="right")
    c.point((7.0, 2.6), r"pQ", pos="right")
    c.point((8.0, 1.1), r"p(Q - 700P)", pos="right", size="scriptsize")
    c.arrow((5.15, 4.35), (7.45, 3.35), label=r"\times p", pos="above", at=0.5, width=style.CTRL)
    c.arrow((5.15, 2.6), (6.85, 2.6), label=r"\times p", pos="below", at=0.5, width=style.CTRL)
    c.arrow((4.3, 3.6), (3.1, 3.6), label="", width=style.CTRL)
    c.text((3.7, 3.95), "reduce", size="scriptsize")
    c.label((7.2, -0.45), r"t(pP)/p = 364,\ t(pQ)/p = 50,\ k = 50/364 = 700", size="footnotesize", pos="center")
