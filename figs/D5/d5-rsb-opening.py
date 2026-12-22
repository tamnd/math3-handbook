"""D5, Chapter 7, fig:rsb-opening. Twelve values of a cubic over F_13, two of them changed.

The program computes the values and checks that no other cubic agrees with the received word in 10 places: a second cubic
agrees with it in at most 5 places. This is tested for all cubics.
"""

from itertools import product

from mhb.figlib import FULL, figure

P, XS = 13, range(1, 13)


def value(f, x):
    return sum(a * x**i for i, a in enumerate(f)) % P


F = (1, 0, 3, 1)
SENT = {x: value(F, x) for x in XS}
assert list(SENT.values()) == [5, 8, 3, 9, 6, 0, 10, 3, 11, 1, 5, 3]
GOT = SENT | {4: 2, 9: 6}
VALUES = [[(x**i) % P for i in range(4)] for x in XS]
for g in product(range(P), repeat=4):
    agree = sum((g[0] + g[1] * v[1] + g[2] * v[2] + g[3] * v[3]) % P == y for v, y in zip(VALUES, GOT.values()))
    assert agree == 10 if g == F else agree <= 5

ALT = ("A grid of 12 columns, x = 1 to 12, and 13 rows, the elements 0 to 12. Each column has one filled point, the "
       "received value: 5, 8, 3, 2, 6, 0, 10, 3, 6, 1, 5, 3. In the columns 4 and 9 a hollow point shows the value that "
       "was sent, 9 and 11, and an arrow goes from it to the received value.")


@figure("d5-rsb-opening", size=(FULL * 0.62, 3.2), alt=ALT)
def draw(c):
    for x in XS:
        c.segment((x, 0), (x, 12), color="light", width=0.5)
        c.label((x, -0.95), str(x), pos="center", size="scriptsize", gap=0, color="muted")
    for y in range(P):
        c.segment((1, y), (12, y), color="light", width=0.5)
        c.label((0.05, y), str(y), pos="center", size="scriptsize", gap=0, color="muted")
    for x in XS:
        if GOT[x] != SENT[x]:
            s = 1 if GOT[x] > SENT[x] else -1
            c.arrow((x, SENT[x] + 0.4 * s), (x, GOT[x] - 0.4 * s), color="ink", width=0.8)
            c.point((x, SENT[x]), color="ink", r=2.6, hollow=True)
        c.point((x, GOT[x]), color="ink" if GOT[x] != SENT[x] else "accent", r=2.8)
