"""C9, Chapter 9, fig:zkpf-extractor. Two conversations with one first message, and why a second accepted answer is
likely.

Left: Schnorr's protocol in the running group with the key x = 123 and y = 4^123 mod 2039 = 572. A prover with fixed
coins sends a = 4^77 mod 2039 = 360. Run twice from the same state, it answers the challenge 5 with z = 692 and the
challenge 9 with z' = 165, and (692 - 165)/(5 - 9) mod 1019 = 123 is the key. The program checks both conversations.

Right: a table of accepted conversations for a cheating prover with 16 values of its coins (rows) and N = 8
challenges (columns), made with random.Random(5) and a different chance of success in each row. The extractor draws a
row and two challenges. The program computes exactly the fraction eps of accepted cells and the probability that both
challenges are accepted and different, sum_r k_r (k_r - 1) / (16 N^2), and asserts the rewinding bound
eps^2 - eps/N from the text, and the numbers printed in the caption.
"""

import random
from fractions import Fraction

from mhb.figlib import figure, style, tint

P, Q, G = 2039, 1019, 4
X = 123
Y = pow(G, X, P)
A = pow(G, 77, P)
assert Y == 572 and A == 360
for e, z in ((5, 692), (9, 165)):
    assert z == (77 + e * X) % Q and pow(G, z, P) == A * pow(Y, e, P) % P
assert (692 - 165) * pow(5 - 9, -1, Q) % Q == X

ROWS, N = 16, 8
rng = random.Random(5)
TABLE = []
for r in range(ROWS):
    p = rng.choice([0.0, 0.15, 0.4, 0.7, 1.0])
    TABLE.append([1 if rng.random() < p else 0 for _ in range(N)])
K = [sum(row) for row in TABLE]
EPS = Fraction(sum(K), ROWS * N)
PAIR = Fraction(sum(k * (k - 1) for k in K), ROWS * N * N)
assert PAIR >= EPS * EPS - EPS / N
assert EPS == Fraction(75, 128) and PAIR == Fraction(99, 256)

ALT = ("Left: a tree. A prover sends a = 360; from the same state it answers the challenge 5 with 692 and the "
       "challenge 9 with 165, and the two answers give the key 123. Right: a grid of 16 rows and 8 columns, with the "
       "accepted cells filled. Five rows are full, and each of the others has between one and six filled cells.")


@figure("c9-zkpf-extractor", size=(5.3, 2.3), panels=2, ratios=(1.15, 0.85), share=False, aspect="auto", alt=ALT)
def extractor(a, b):
    a.view(-0.3, 6.4, -0.2, 4.2)
    a.rounded_rect(0.0, 1.6, 1.4, 2.4, 0.12, color="ink", width=style.CTRL)
    a.label((0.7, 2.0), r"\mathcal{P}^*", pos="center")
    a.arrow((1.4, 2.0), (2.6, 2.0), label=r"a = 360", pos="above", at=0.5)
    a.arrow((2.7, 2.1), (3.8, 3.2), label=r"e = 5", pos="above left", at=0.5)
    a.arrow((2.7, 1.9), (3.8, 0.8), label=r"e' = 9", pos="below left", at=0.5)
    a.label((3.85, 3.25), r"z = 692", pos="right", size="footnotesize")
    a.label((3.85, 0.75), r"z' = 165", pos="right", size="footnotesize")
    a.label((4.4, 2.0), r"w = \tfrac{692 - 165}{5 - 9} = 123", pos="center", size="footnotesize")
    b.view(-0.6, 8.4, -1.2, 16.4)
    for r, row in enumerate(TABLE):
        for c, v in enumerate(row):
            y = ROWS - 1 - r
            b.polygon([(c, y), (c + 0.9, y), (c + 0.9, y + 0.9), (c, y + 0.9)],
                      fill=tint("accent", 0.35) if v else "white", color="muted", width=style.CONSTR)
    b.label((4.0, -0.2), r"\text{challenges}", pos="below", size="footnotesize", gap=2)
    b.label((-0.2, 8.0), r"\text{coins}", pos="left", size="footnotesize", gap=2)
