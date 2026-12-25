"""D5, Chapter 8, fig:bwd-opening. Nine values of a quadratic polynomial over F_13, three of them changed.

The program computes the values and checks for all polynomials of degree at most 2 that no other one agrees with the
received word in 6 places.
"""

from itertools import product

from mhb.figlib import FULL, figure

P, XS = 13, range(9)


def value(f, x):
    return sum(a * x**i for i, a in enumerate(f)) % P


F = (3, 5, 1)
SENT = [value(F, x) for x in XS]
GOT = [3, 2, 4, 1, 7, 1, 11, 9, 3]
assert SENT == [3, 9, 4, 1, 0, 1, 4, 9, 3]
WRONG = [x for x in XS if GOT[x] != SENT[x]]
assert WRONG == [1, 4, 6]
for g in product(range(P), repeat=3):
    agree = sum(value(g, x) == GOT[x] for x in XS)
    assert agree == 6 if g == F else agree < 6

ALT = ("A grid of 9 columns, x = 0 to 8, and 13 rows, the elements 0 to 12. Each column has one filled point, the "
       "received value: 3, 2, 4, 1, 7, 1, 11, 9, 3. In the columns 1, 4 and 6 a hollow point shows the value that was "
       "sent, 9, 0 and 4, and an arrow goes from it to the received value.")


@figure("d5-bwd-opening", size=(FULL * 0.62, 3.2), aspect="auto", alt=ALT)
def draw(c):
    for x in XS:
        c.segment((x, 0), (x, 12), color="light", width=0.5)
        c.label((x, -0.9), str(x), pos="center", size="scriptsize", gap=0, color="muted")
    for y in range(P):
        c.segment((0, y), (8, y), color="light", width=0.5)
        c.label((-0.5, y), str(y), pos="center", size="scriptsize", gap=0, color="muted")
    for x in XS:
        if x in WRONG:
            s = 1 if GOT[x] > SENT[x] else -1
            c.arrow((x, SENT[x] + 0.4 * s), (x, GOT[x] - 0.4 * s), color="ink", width=0.8)
            c.point((x, SENT[x]), color="ink", r=2.6, hollow=True)
        c.point((x, GOT[x]), color="ink" if x in WRONG else "accent", r=2.8)
