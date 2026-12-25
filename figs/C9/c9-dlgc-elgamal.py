"""C9, Chapter 6, fig:dlgc-elgamal. The two games of the proof of thm:dlgc-elgamal.

A diagram with two rows. In each row the distinguisher D gets a triple (X, Y, Z), gives the adversary A the public
key X and the challenge (Y, m_b Z), and says 1 when A guesses b. The program checks the two facts that the figure
states, in the running group of order 1019 modulo 2039. With X = 572, Y = 1777 and the real Z = 348 the challenge for
m = 530 is the ElGamal ciphertext (1777, 930) for r = 456. With a uniform Z, the product m Z is uniform: for each
message m the map Z -> m Z is a bijection of the group, so the law of the challenge does not depend on b.
"""

from mhb.figlib import figure, tint

P, Q, G = 2039, 1019, 4
GROUP = sorted({pow(G, k, P) for k in range(Q)})
assert len(GROUP) == Q
X, Y, Z = pow(G, 123, P), pow(G, 456, P), pow(G, 123 * 456, P)
assert (X, Y, Z) == (572, 1777, 348)
assert (Y, 530 * Z % P) == (pow(G, 456, P), 530 * pow(X, 456, P) % P) == (1777, 930)
for m in (1, 530, 1681):
    assert sorted(m * z % P for z in GROUP) == GROUP

ALT = ("Two rows of three boxes. Top row, the real world: the first box holds the triple g to the a, g to the b, g to "
       "the ab; an arrow leads to the second box, where A gets the public key X and the challenge Y, m_b times Z; "
       "this is the ElGamal ciphertext, so the third box says that D outputs 1 with the probability that A wins the "
       "game. Bottom row, the random world: the triple g to the a, g to the b, g to the c; the challenge Y, m_b "
       "times Z, where m_b times Z is uniform whatever b is; the third box says that D outputs 1 with probability "
       "one half.")

ROWS = [
    ("real", r"(g^a,\ g^b,\ g^{ab})", r"(g^b,\ m_b\, g^{ab})", r"= \mathrm{Enc}(X, m_b)", r"\Pr[b' = b]"),
    ("random", r"(g^a,\ g^b,\ g^{c})", r"(g^b,\ m_b\, g^{c})", r"m_b\, g^c \text{ uniform}", r"\tfrac12"),
]


@figure("c9-dlgc-elgamal", size=(5.3, 2.4), aspect="auto", alt=ALT)
def elgamal(c):
    c.view(-0.2, 16.4, -0.4, 7.4)
    widths = (4.2, 5.2, 3.6)
    gap = 1.5
    for j, (world, triple, chal, note, prob) in enumerate(ROWS):
        y0 = 3.9 - 3.7 * j
        x = 0.0
        acc = j == 1
        for i, w in enumerate(widths):
            fill = tint("accent", 0.9) if acc else None
            c.rounded_rect(x, y0, x + w, y0 + 3.0, 0.3, color="accent" if acc else "ink", fill=fill)
            cx = x + w / 2
            if i == 0:
                c.text((cx, y0 + 2.4), world + " world", size="footnotesize")
                c.label((cx, y0 + 1.1), triple, pos="center", size="footnotesize")
            elif i == 1:
                c.label((cx, y0 + 2.2), r"\mathcal{A} \text{ gets } pk = X", pos="center", size="footnotesize")
                c.label((cx, y0 + 1.3), r"c^* = " + chal, pos="center", size="footnotesize")
                c.label((cx, y0 + 0.5), note, pos="center", size="footnotesize")
            else:
                c.label((cx, y0 + 2.1), r"\Pr[\mathcal{D} = 1]", pos="center", size="footnotesize")
                c.label((cx, y0 + 1.0), r"= " + prob, pos="center", size="footnotesize")
            if i < 2:
                c.arrow((x + w + 0.15, y0 + 1.5), (x + w + gap - 0.15, y0 + 1.5))
            x += w + gap
