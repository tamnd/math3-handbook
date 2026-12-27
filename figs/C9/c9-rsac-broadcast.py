"""C9, Chapter 5, fig:rsac-broadcast. The sizes in ex:rsac-broadcast on a scale of log10.

The program asserts the ciphertexts, the residue X modulo M = N1 N2 N3 that the Chinese remainder theorem gives, and
that X is the cube of 2024.
"""

from math import log10, prod

from mhb.figlib import figure, style

M_ = 2024
NS = [1032247, 1081519, 1157551]
CS = [pow(M_, 3, n) for n in NS]
assert CS == [461920, 545170, 1089562]
BIG = prod(NS)
assert BIG == 1292283851377800343
X = sum(c * (BIG // n) * pow(BIG // n, -1, n) for c, n in zip(CS, NS)) % BIG
assert X == M_ ** 3 == 8291469824
assert NS[0] * NS[1] > X

ALT = ("A horizontal scale of powers of ten from 1 to 10 to the 19. Marks show the message 2024 near 10 to the 3.3, "
       "the three moduli together near 10 to the 6, the cube 8291469824 near 10 to the 9.9, the product of two "
       "moduli near 10 to the 12 and the product M of three moduli near 10 to the 18.1. The cube lies left of M.")


@figure("c9-rsac-broadcast", size=(5.2, 0.9), aspect="auto", alt=ALT)
def broadcast(c):
    c.view(-0.6, 19.6, -0.9, 0.9)
    c.segment((0, 0), (19, 0), color="ink", width=style.AXIS)
    for k in range(0, 20, 3):
        c.tick((k, 0), length=3)
        c.label((k, 0), f"10^{{{k}}}", pos="below", size="scriptsize", gap=4)
    marks = [(log10(M_), "m", "accent"), (log10(NS[1]), "N_1, N_2, N_3", "ink"), (log10(X), "m^3", "accent"),
             (log10(NS[0] * NS[1]), "N_1 N_2", "ink"), (log10(BIG), "M", "ink")]
    for x, name, col in marks:
        c.point((x, 0), color=col, r=2.0)
        c.label((x, 0), name, pos="above", size="footnotesize", color=col, gap=5)
    for n in NS:
        c.point((log10(n), 0), color="ink", r=1.4)
