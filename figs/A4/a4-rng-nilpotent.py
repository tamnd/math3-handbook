"""A4, Chapter 1, fig:rng-nilpotent. The nilpotent and the idempotent elements of Z/n for n = 12, 36 and 72.

Each ring is drawn as a block with rows of twelve elements: 0 to 11 in the first row, 12 to 23 in the second, and so
on. A nilpotent cell is dark and an idempotent cell is ringed; 0 is both. The nilpotents are the multiples of 6, the
product of the primes that divide n, so they fill the columns 0 and 6, and there are n/6 of them: 2, 6 and 12. Each
ring has four idempotents, one for each subset of the primes {2, 3}. The program finds both kinds by powers and
squares and checks these counts.
"""

from mhb.figlib import FULL, figure, style, tint

NS = [12, 36, 72]
C = 12       # the elements in a row


def nilpotent(a, n):
    return pow(a, n, n) == 0


NIL = {n: [a for a in range(n) if nilpotent(a, n)] for n in NS}
IDEM = {n: [a for a in range(n) if a * a % n == a] for n in NS}
assert all(NIL[n] == list(range(0, n, 6)) for n in NS)
assert [len(NIL[n]) for n in NS] == [2, 6, 12]
assert IDEM == {12: [0, 1, 4, 9], 36: [0, 1, 9, 28], 72: [0, 1, 9, 64]}

ALT = ("Three blocks of cells with twelve cells in each row: one row for Z/12, three rows for Z/36 and six rows for "
       "Z/72, numbered from 0 in reading order. In each block the cells of the columns 0 and 6 are dark: they are "
       "the nilpotents, 2, 6 and 12 of them. Four cells in each block are ringed, the idempotents: 0, 1, 4 and 9 in "
       "Z/12; 0, 1, 9 and 28 in Z/36; 0, 1, 9 and 64 in Z/72.")


def block(c, n):
    for a in range(n):
        x, y = a % C, -(a // C)
        nil = a in NIL[n]
        fill = tint("accent", 0.2) if nil else tint("ink", 0.93)
        c.path([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], closed=True, color="white", width=0.5, fill=fill)
        c.label((x + 0.5, y + 0.5), str(a), pos="center", size="tiny", color="white" if nil else "ink")
        if a in IDEM[n]:
            c.circle((x + 0.5, y + 0.5), 0.47, color="ink", width=style.VECTOR)
    c.caption = rf"$\mathbb{{Z}}/{n}$: {len(NIL[n])} nilpotents"


@figure("a4-rng-nilpotent", size=(FULL, 1.9), panels=3, alt=ALT)
def nil(a, b, c):
    for canvas, n in zip((a, b, c), NS):
        block(canvas, n)
