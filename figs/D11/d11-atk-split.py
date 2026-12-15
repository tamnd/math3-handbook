"""D11, Chapter 1, fig:atk-split. The numbers 1 to 8 and 1 to 11 split into two sets with equal sums.

Each number is a cell; the cells of one set are tinted, the others are white. The method: the program builds the
split of Section 6: for n = 8 the blocks 1-4 and 5-8 each give a + (a + 3) to one set and (a + 1) + (a + 2) to the
other; for n = 11 the start 1 + 2 = 3 is followed by the blocks 4-7 and 8-11. It checks that the two sums are equal
and that n(n + 1)/2 is even for both.
"""

from mhb.figlib import FULL, figure, tint


def split(n):
    assert n % 4 in (0, 3)
    a, b, start = (set(), set(), 1) if n % 4 == 0 else ({1, 2}, {3}, 4)
    for s in range(start, n + 1, 4):
        a |= {s, s + 3}
        b |= {s + 1, s + 2}
    return a, b


ROWS = [8, 11]
for n in ROWS:
    A, B = split(n)
    assert A | B == set(range(1, n + 1)) and not A & B and sum(A) == sum(B) == n * (n + 1) // 4

S = 0.42
ALT = ("Two rows of numbered cells. The first row has 1 to 8; the cells 1, 4, 5 and 8 are tinted. The second row has "
       "1 to 11; the cells 1, 2, 4, 7, 8 and 11 are tinted. At the end of each row the two sums are written: 18 = 18 "
       "and 33 = 33.")


@figure("d11-atk-split", size=(FULL, 1.0), alt=ALT)
def split_fig(c):
    for r, n in enumerate(ROWS):
        A, B = split(n)
        y = -r * (S + 0.3)
        for k in range(1, n + 1):
            x = (k - 1) * S
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="ink", width=0.5,
                      fill=tint("accent", 0.7) if k in A else "white")
            c.label((x + S / 2, y + S / 2), str(k), pos="center", size="footnotesize")
        c.label((n * S + 0.25, y + S / 2), f"{sum(A)} = {sum(B)}", pos="right")
