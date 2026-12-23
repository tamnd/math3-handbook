"""N16, Chapter 6, fig:gkm-cylinders. The intervals of rank 1 and rank 2 on [0, 1].

The ends come from the recurrence of the convergents with fractions. The program asserts that they are p_n/q_n and
(p_n + p_{n-1})/(q_n + q_{n-1}), that the length is 1/(q_n (q_n + q_{n-1})), that I(1, 2) is from 2/3 to 3/4, and
that the shown intervals of rank 2 lie in their interval of rank 1 without overlap.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def interval(word):
    p0, p1, q0, q1 = 1, 0, 0, 1
    for a in word:
        p0, p1, q0, q1 = p1, a * p1 + p0, q1, a * q1 + q0
    x, y = Fr(p1, q1), Fr(p1 + p0, q1 + q0)
    assert abs(x - y) == Fr(1, q1 * (q1 + q0)) and (x < y) == (len(word) % 2 == 0)
    return min(x, y), max(x, y)


ONE = {k: interval((k,)) for k in range(1, 41)}
TWO = {(j, k): interval((j, k)) for j in range(1, 13) for k in range(1, 31)}
assert ONE[1] == (Fr(1, 2), 1) and TWO[1, 2] == (Fr(2, 3), Fr(3, 4)) and TWO[1, 1] == (Fr(1, 2), Fr(2, 3))
assert all(ONE[j][0] <= a < b <= ONE[j][1] for (j, _), (a, b) in TWO.items())
assert all(TWO[j, k][1] == TWO[j, k + 1][0] for j in range(1, 13) for k in range(1, 30))

ALT = ("Two rows of rectangles over the unit interval. In the upper row the digit 1 fills the right half and the "
       "larger digits follow to the left. In the lower row each of these intervals is cut again, with the second "
       "digit 1 on the left side of each interval.")


def row(c, cells, y0, y1):
    for (a, b), odd in cells:
        c.region([(a, y0), (b, y0), (b, y1), (a, y1)], color="accent" if odd else "light", k=0.7 if odd else 0.6,
                 edge="ink", width=0.35)


@figure("n16-gkm-cylinders", size=(FULL * 0.95, 1.75), aspect="auto", alt=ALT)
def cylinders(c):
    row(c, [((float(a), float(b)), k % 2) for k, (a, b) in ONE.items()], 1.35, 2.15)
    row(c, [((float(a), float(b)), k % 2) for (_, k), (a, b) in TWO.items()], 0.25, 1.05)
    c.segment((0, 0), (1, 0), color="ink", width=0.6)
    for x, name in ((0, "0"), (1 / 5, r"\tfrac15"), (1 / 4, r"\tfrac14"), (1 / 3, r"\tfrac13"), (1 / 2, r"\tfrac12"),
                    (2 / 3, r"\tfrac23"), (3 / 4, r"\tfrac34"), (1, "1")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), name, pos="below", size="scriptsize", gap=3)
    for k in range(1, 5):
        a, b = ONE[k]
        c.label((float(a + b) / 2, 1.75), str(k), pos="center", size="footnotesize")
    for w in ((1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (3, 1)):
        a, b = TWO[w]
        c.label((float(a + b) / 2, 0.65), str(w[1]), pos="center", size="scriptsize")
    c.label((1.01, 1.75), "a_1", pos="right", size="footnotesize")
    c.label((1.01, 0.65), "a_2", pos="right", size="footnotesize")
