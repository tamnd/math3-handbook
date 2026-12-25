"""G7, Chapter 10, fig:grsm-count. The shares of the Schubert cells among the lines of P^3 over F_q.

The program counts the planes of F_q^4 for q = 2 and 3 by a list of all pairs of vectors, and checks the sum
q^4 + q^3 + 2 q^2 + q + 1 against the quotient of the products for q = 2, 3, 4, 5.
"""

from itertools import product

from mhb.figlib import FULL, figure

DIMS = [4, 3, 2, 1, 0]
MULT = [1, 1, 2, 1, 1]
QS = [2, 3, 4, 5]
sizes = lambda q: [m * q ** d for m, d in zip(MULT, DIMS)]
for q in QS:
    assert sum(sizes(q)) * (q * q - 1) * (q * q - q) == (q ** 4 - 1) * (q ** 4 - q)
assert [sum(sizes(q)) for q in QS] == [35, 130, 357, 806]
for q in (2, 3):
    V = [v for v in product(range(q), repeat=4) if any(v)]
    lines = {frozenset(tuple((s * a + t * b) % q for a, b in zip(v, w)) for s in range(q) for t in range(q))
             for v in V for w in V}
    assert sum(len(l) == q * q for l in lines) == sum(sizes(q))
share = [sizes(q)[0] / sum(sizes(q)) for q in QS]
assert share == sorted(share)

K = [0.0, 0.35, 0.58, 0.77, 0.9]                              # tints of the five parts
ALT = ("Four horizontal bars of equal length for q = 2, 3, 4 and 5. Each bar has five parts, for the cells of dimension 4, "
       "3, 2, 1 and 0. The first and darkest part grows from less than half of the bar to more than three quarters. The "
       "numbers on the right are 35, 130, 357 and 806.")


@figure("g7-grsm-count", size=(FULL * 0.86, 1.95), alt=ALT)
def count(cv):
    L, T = 10.0, 0.72
    for n, q in enumerate(QS):
        x, y = 0.0, -n * 1.1
        for part, k in zip(sizes(q), K):
            w = L * part / sum(sizes(q))
            cv.region([(x, y), (x + w, y), (x + w, y + T), (x, y + T)], color="accent", k=k, edge="white", width=0.6)
            if n == 0:
                d = DIMS[K.index(k)]
                cv.label((x + w / 2, y + T + 0.12), ["1", "q", "2q^2", "q^3", "q^4"][d], pos="above")
            x += w
        cv.label((-0.2, y + T / 2), f"q = {q}", pos="left")
        cv.label((L + 0.2, y + T / 2), str(sum(sizes(q))), pos="right")
    cv.view(-1.6, L + 1.2, -3 * 1.1 - 0.1, T + 0.75)
