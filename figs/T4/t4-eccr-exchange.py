"""T4, Chapter 7, fig:eccr-exchange.

The elliptic curve Diffie-Hellman exchange on y^2 = x^3 + x + 1 over F_101 with G = (8, 4). Alice's box on the left
holds her secret a = 6 and Bob's box on the right holds b = 11. An arrow from Alice to Bob carries A = 6G = (11, 38),
and an arrow from Bob to Alice carries B = 11G = (93, 84). Under each box is the shared point that each computes,
aB = bA = 66G = (32, 28). Between the boxes a line lists what an eavesdropper sees: the curve, G, A and B.

The method: the program computes the multiples by double-and-add modulo 101 and checks A, B, 6B, 11A and 66G.
"""

from mhb.figlib import FULL, figure

P = 101


def add(A, B):
    if A is None:
        return B
    if B is None:
        return A
    if A[0] == B[0] and (A[1] + B[1]) % P == 0:
        return None
    if A == B:
        lam = (3 * A[0] * A[0] + 1) * pow(2 * A[1], -1, P) % P
    else:
        lam = (B[1] - A[1]) * pow(B[0] - A[0], -1, P) % P
    x = (lam * lam - A[0] - B[0]) % P
    return (x, (lam * (A[0] - x) - A[1]) % P)


def mul(n, Q):
    R = None
    for d in bin(n)[2:]:
        R = add(R, R)
        if d == "1":
            R = add(R, Q)
    return R


G = (8, 4)
A, B = mul(6, G), mul(11, G)
K = mul(66, G)
assert A == (11, 38) and B == (93, 84) and K == (32, 28)
assert mul(6, B) == K and mul(11, A) == K

ALT = ("Two rounded boxes, Alice on the left with the secret a = 6 and Bob on the right with the secret b = 11. An "
       "arrow from Alice to Bob is labelled A = (11, 38), and an arrow from Bob to Alice is labelled B = (93, 84). "
       "Under Alice: aB = (32, 28). Under Bob: bA = (32, 28). In the middle, under the arrows: Eve sees "
       "the curve, G, A and B.")


@figure("t4-eccr-exchange", size=(FULL, 1.6), aspect="equal", alt=ALT)
def exchange(c):
    c.view(-0.2, 12.2, -1.2, 2.3)
    for x0, who, sec, res in ((0.0, "Alice", r"secret $a = 6$", r"$aB = (32, 28)$"),
                              (8.6, "Bob", r"secret $b = 11$", r"$bA = (32, 28)$")):
        c.rounded_rect(x0, 0.0, x0 + 3.4, 2.0, 0.2, color="muted", width=0.6)
        c.text((x0 + 1.7, 1.45), who, pos="center")
        c.text((x0 + 1.7, 0.6), sec, pos="center", size="footnotesize")
        c.text((x0 + 1.7, -0.75), res, pos="center", size="footnotesize", color="accent")
    c.arrow((3.6, 1.45), (8.4, 1.45))
    c.text((6.0, 1.45), r"$A = 6G = (11, 38)$", pos="above", size="footnotesize")
    c.arrow((8.4, 0.55), (3.6, 0.55))
    c.text((6.0, 0.55), r"$B = 11G = (93, 84)$", pos="above", size="footnotesize")
    c.segment((3.9, -0.25), (8.1, -0.25), color="light", width=0.5, dash="dashed")
    c.text((6.0, -0.75), r"Eve sees $E$, $G$, $A$, $B$", pos="center", size="footnotesize", color="muted")
