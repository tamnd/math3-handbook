"""S21, Chapter 11, fig:rvr-balance (03-rvr-expected.md).

The larger number M of two dice has P(M = m) = (2m - 1)/36. Drawn as weights on a board, the board balances at
E(M) = 161/36, about 4.47, right of the middle 3.5.
"""
from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure, tint

COUNT = {m: 0 for m in range(1, 7)}
for r, b in product(range(1, 7), repeat=2):
    COUNT[max(r, b)] += 1
assert all(COUNT[m] == 2 * m - 1 for m in COUNT)
MEAN = Fraction(sum(m * n for m, n in COUNT.items()), 36)
assert MEAN == Fraction(161, 36)
H = 0.25  # height of one outcome in units


@figure("s21-rvr-balance", size=(FULL * 0.75, 2.2), alt="Six bars on a board at the places 1 to 6, with the heights 1, 3, 5, 7, 9 and 11 thirty-sixths. Under the board a small triangle at about 4.47 holds it in balance. The board is labelled with the numbers 1 to 6.")
def balance(c):
    c.polygon([(0.4, -0.12), (6.6, -0.12), (6.6, 0), (0.4, 0)], fill=tint("muted", 0.5), color="ink")
    for m, n in COUNT.items():
        c.polygon([(m - 0.3, 0), (m + 0.3, 0), (m + 0.3, n * H), (m - 0.3, n * H)], fill=tint("accent", 0.6),
                  color="accent")
        c.label((m, n * H), f"\\tfrac{{{n}}}{{36}}", pos="above", size="footnotesize")
        c.label((m, -0.12), str(m), pos="below", size="footnotesize", gap=1.5)
    x = float(MEAN)
    c.polygon([(x, -0.12), (x - 0.3, -0.75), (x + 0.3, -0.75)], fill=tint("ink", 0.2), color="ink")
    c.label((x + 0.35, -0.5), "E(M) \\approx 4.47", pos="right", size="small")
