"""T1, Chapter 2, fig:ord-diffie-hellman. The Diffie-Hellman exchange with p = 23 and g = 5.

Alice keeps the secret a = 6 and sends A = 5^6 mod 23 = 8. Bob keeps the secret b = 15 and sends B = 5^15 mod 23 =
19. Alice computes B^a = 19^6 = 2 and Bob computes A^b = 8^15 = 2, the shared key. The public numbers p, g, A, B sit
in the middle; the secrets sit at the sides. The program computes the numbers and checks that both keys agree.
"""

from mhb.figlib import FULL, figure, tint

P, G, A_, B_ = 23, 5, 6, 15
A, B = pow(G, A_, P), pow(G, B_, P)
K1, K2 = pow(B, A_, P), pow(A, B_, P)
assert (A, B, K1, K2) == (8, 19, 2, 2)

ALT = ("Three boxes. The left box, Alice, holds the secret a = 6 and the key 19 to the 6 = 2. The right box, Bob, "
       "holds the secret b = 15 and the key 8 to the 15 = 2. The middle box, public, holds p = 23, g = 5, A = 8 and "
       "B = 19. Arrows carry A from Alice to the middle and B from Bob to the middle.")


@figure("t1-ord-diffie-hellman", size=(FULL, 1.6), alt=ALT)
def exchange(c):
    def box(x0, x1, color, title, lines):
        c.rounded_rect(x0, -0.75, x1, 0.55, 0.08, color=color, width=0.6, fill=tint(color, 0.9))
        c.text(((x0 + x1) / 2, 0.38), title, pos="center", size="footnotesize")
        for k, s in enumerate(lines):
            c.label(((x0 + x1) / 2, 0.08 - 0.27 * k), s, pos="center", size="footnotesize")
    box(0.0, 1.7, "series1", "Alice", [r"a = 6", r"A = 5^6 \bmod 23 = 8", r"B^a = 19^6 \equiv 2"])
    box(2.3, 4.0, "muted", "public", [r"p = 23, \ g = 5", r"A = 8", r"B = 19"])
    box(4.6, 6.3, "series2", "Bob", [r"b = 15", r"B = 5^{15} \bmod 23 = 19", r"A^b = 8^{15} \equiv 2"])
    c.arrow((1.72, -0.19), (2.28, -0.19), color="series1", width=0.8)
    c.arrow((4.58, -0.46), (4.02, -0.46), color="series2", width=0.8)
