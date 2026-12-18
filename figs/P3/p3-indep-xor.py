"""P3, Chapter 3, fig:indep-xor. The four outcomes of two fair bits and three pairwise independent events.

Each panel is the square of the outcomes (b1, b2) of two fair bits, each with probability 1/4. (a) A = {B1 = 1}.
(b) B = {B2 = 1}. (c) C = {B1 + B2 = 1 mod 2}, the XOR. Each event has two of the four outcomes, any two of them
share exactly one outcome, so P(A ∩ B) = 1/4 = P(A) P(B) for each pair, while A ∩ B ∩ C is empty and
P(A) P(B) P(C) = 1/8. The program checks these counts.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

OUT = [(b1, b2) for b1 in (0, 1) for b2 in (0, 1)]
EV = {"A": lambda b: b[0] == 1, "B": lambda b: b[1] == 1, "C": lambda b: (b[0] ^ b[1]) == 1}
for e, f in combinations(EV, 2):
    assert sum(EV[e](b) and EV[f](b) for b in OUT) == 1
assert sum(all(g(b) for g in EV.values()) for b in OUT) == 0

ALT = ("Three panels, each a two by two square of the outcomes 00, 01, 10 and 11 of two bits. (a) The cells 10 and "
       "11 are in the accent. (b) The cells 01 and 11. (c) The cells 01 and 10, where the bits differ.")


def panel(c, name, cap):
    for b in OUT:
        x, y = b
        if EV[name](b):
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=0.6)
        c.text((x + 0.5, y + 0.5), f"{b[0]}{b[1]}", size="footnotesize")
    for k in range(3):
        c.segment((k, 0), (k, 2), color="ink", width=0.5)
        c.segment((0, k), (2, k), color="ink", width=0.5)
    c.label((1, 0), "b_1", pos="below", size="footnotesize", gap=3)
    c.label((0, 1), "b_2", pos="left", size="footnotesize", gap=3)
    c.caption = cap


@figure("p3-indep-xor", size=(FULL, 1.7), panels=3, alt=ALT)
def xor(a, b, c):
    panel(a, "A", r"$E_1 = \{B_1 = 1\}$")
    panel(b, "B", r"$E_2 = \{B_2 = 1\}$")
    panel(c, "C", r"$E_3 = \{B_1 \oplus B_2 = 1\}$")
