"""T1, Chapter 10, fig:cheb-kummer. Pascal's triangle modulo 2, rows 0 to 31.

The entry C(n, k) is drawn dark when it is odd and light when it is even. By Kummer's theorem v_2(C(n, k)) is the
number of carries when k and n - k are added in base 2, so C(n, k) is odd exactly when the binary digits of k are
among those of n (no carry). The program checks this against the binomial coefficients and counts 3^5 = 243 odd
entries in the 32 rows.
"""

from math import comb

from mhb.figlib import FULL, figure

R = 32
ODD = [[comb(n, k) % 2 == 1 for k in range(n + 1)] for n in range(R)]
for n in range(R):
    for k in range(n + 1):
        assert ODD[n][k] == ((k & n) == k)
assert sum(map(sum, ODD)) == 243

ALT = ("Pascal's triangle with 32 rows drawn as small squares, dark where the entry is odd and light where it is "
       "even. The dark squares form a Sierpinski triangle: row 31 is all dark, and row 32 would have dark squares "
       "only at its ends.")


@figure("t1-cheb-kummer", size=(FULL * 0.62, 2.9), aspect="equal", alt=ALT)
def plot(c):
    for n in range(R):
        for k in range(n + 1):
            x, y = k - n / 2, -n
            sq = [(x - 0.45, y - 0.45), (x + 0.45, y - 0.45), (x + 0.45, y + 0.45), (x - 0.45, y + 0.45)]
            if ODD[n][k]:
                c.region(sq, color="accent", k=0.0)
            else:
                c.region(sq, color="muted", k=0.85)
    c.label((-0.5, 0.2), "n = 0", pos="left", size="scriptsize", math=False)
    c.label((-16, -31), "n = 31", pos="left", size="scriptsize", math=False)
