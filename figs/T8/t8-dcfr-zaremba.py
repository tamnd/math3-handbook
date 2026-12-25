"""T8, Chapter 2, fig:dcfr-zaremba. The least bound z(q) of the partial quotients of a fraction with the denominator q.

For each q from 2 to 200 the program takes the least value of max(a_1, ..., a_n) over the fractions a/q = [0; a_1, ..., a_n] in
lowest terms with a_n >= 2. It checks the numbers of the text: 97 twos, 91 threes, eight fours, and fives for 6, 54, 150.
"""

from math import gcd

from mhb.figlib import FULL, figure

LIMIT = 200


def bound(q):
    best = q
    for a in range(1, q):
        if gcd(a, q) == 1:
            x, y, top = q, a, 0
            while y:
                top = max(top, x // y)
                x, y = y, x % y
            best = min(best, top)
    return best


Z = {q: bound(q) for q in range(2, LIMIT + 1)}
assert [list(Z.values()).count(b) for b in range(1, 7)] == [0, 97, 91, 8, 3, 0]
assert [q for q in Z if Z[q] == 5] == [6, 54, 150]
FOUR = [q for q in Z if Z[q] == 4]
assert FOUR == [20, 28, 38, 42, 90, 96, 156, 164]

ALT = ("Short vertical strokes over the denominators q from 2 to 200 at the heights 2, 3, 4 and 5. The heights 2 and "
       "3 are full of strokes. There are eight strokes at the height 4, and three at the height 5, for q = 6, 54 and "
       "150.")


@figure("t8-dcfr-zaremba", size=(FULL, 1.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-14, 212, 0.55, 5.9)
    c.axes(0, LIMIT + 7, 1, 5.8, xlabel="q", ylabel="z(q)", xticks=[50, 100, 150, 200], yticks=[2, 3, 4, 5], origin=(0, 1), over=0)
    for b in (2, 3, 4, 5):
        c.segment((0, b), (LIMIT, b), color="light", width=0.4)
    for q, b in Z.items():
        c.segment((q, b - 0.16), (q, b + 0.16), color="series1" if b >= 4 else "ink", width=0.7)
        if b == 5:
            c.label((q, b + 0.12), str(q), pos="above", size="scriptsize", gap=2)
