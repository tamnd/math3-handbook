"""T2, Chapter 11, fig:padl-cantor. Three steps in the construction of the Cantor set with classes of Z_2.

The map h sends the sum of a_i 2^i to the sum of 2 a_i / 3^(i+1). The program applies h to the residues modulo 2^10
and checks that each interval of step k contains the images of one class modulo 2^k.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint


def h(x, n=10):
    return sum(F(2 * (x >> i & 1), 3 ** (i + 1)) for i in range(n))


STEPS = [[F(0)]]
for k in range(1, 4):
    STEPS.append([a + t for a in STEPS[-1] for t in (F(0), F(2, 3 ** k))])
CLASS = []
for k, lefts in enumerate(STEPS):
    row = []
    for a in lefts:
        cls = {x % 2 ** k for x in range(1024) if a <= h(x) <= a + F(1, 3 ** k)}
        assert len(cls) == 1
        row += cls
    CLASS.append(row)
assert CLASS == [[0], [0, 1], [0, 2, 1, 3], [0, 4, 2, 6, 1, 5, 3, 7]]

ALT = ("The interval from 0 to 1 and below it the first three steps of the Cantor set. The two intervals of the first "
       "step have the labels 0 and 1, the four of the second step have 0, 2, 1, 3, and the eight of the third step "
       "have 0, 4, 2, 6, 1, 5, 3, 7.")


@figure("t2-padl-cantor", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.15, 1.02, -4.1, 0.75)
    for k, lefts in enumerate(STEPS):
        y = -1.2 * k
        for a, r in zip(lefts, CLASS[k]):
            x0, x1 = float(a), float(a + F(1, 3 ** k))
            c.polygon([(x0, y - 0.11), (x1, y - 0.11), (x1, y + 0.11), (x0, y + 0.11)], fill=tint("accent", 0.5),
                      color="accent", width=0.6)
            if k:
                c.label(((x0 + x1) / 2, y - 0.11), str(r), pos="below", size="footnotesize")
        if k:
            c.label((-0.02, y - 0.35), rf"\text{{mod }}{2 ** k}", pos="left", size="footnotesize", color="muted")
    c.label((0, 0.11), "0", pos="above", size="footnotesize", color="muted")
    c.label((1, 0.11), "1", pos="above", size="footnotesize", color="muted")
