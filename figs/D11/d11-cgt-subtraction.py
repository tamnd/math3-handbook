"""D11, Chapter 12, fig:cgt-subtraction. The P-positions of two subtraction games.

Left: the game where a move takes 1, 3 or 4 stones, positions 0 to 34 in rows of 7. The P-positions, shaded, are the
numbers that leave 0 or 2 on division by 7, so they fill two columns. Right: the game of Putnam 2006, A2, where a
move takes p - 1 stones for a prime p, positions 0 to 71 in rows of 12. Its P-positions 0, 3, 8, 11, 32, 35, 56, 59,
64, 67 follow no period. The method: the program finds the P-positions by backward induction and checks them.
"""

from mhb.figlib import FULL, figure, tint


def p_positions(moves, n):
    p = []
    for x in range(n):
        p.append(all(not p[x - k] for k in moves if k <= x))
    return p


A = p_positions((1, 3, 4), 35)
assert [x for x in range(35) if A[x]] == [x for x in range(35) if x % 7 in (0, 2)]

PRIMES = [q for q in range(2, 80) if all(q % d for d in range(2, q))]
B = p_positions([q - 1 for q in PRIMES], 72)
assert [x for x in range(72) if B[x]] == [0, 3, 8, 11, 32, 35, 56, 59, 64, 67]

ALT = ("Left: a table of the numbers 0 to 34 in five rows of seven; the first and third columns, the numbers 0, 2, 7, 9 "
       "and so on, are shaded. Right: a table of the numbers 0 to 71 in six rows of twelve; the cells 0, 3, 8, 11, 32, "
       "35, 56, 59, 64 and 67 are shaded.")


def table(c, p, width, s):
    rows = (len(p) + width - 1) // width
    for x in range(len(p)):
        i, j = divmod(x, width)
        x0, y0 = j * s, (rows - 1 - i) * s
        f = tint("accent", 0.55) if p[x] else None
        c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="muted", width=0.4, fill=f)
        c.label((x0 + s / 2, y0 + s / 2), str(x), pos="center", size="scriptsize")


@figure("d11-cgt-subtraction", size=(FULL, 2.0), panels=2, alt=ALT, ratios=(7, 12))
def subtraction(left, right):
    table(left, A, 7, 0.36)
    table(right, B, 12, 0.36)
