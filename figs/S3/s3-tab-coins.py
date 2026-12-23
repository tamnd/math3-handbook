"""S3, Chapter 3, fig:tab-coins. Coins of one kind: (a) 7 coins of 2; (b) 5 coins of 5; (c) 4 coins of 10.

Method: coin() of the kit in rows of at most 4, with the sizes of the kit so the three kinds differ in size; the three panels have the same width. The code checks the values 14, 25 and 40.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import COIN_SIZE, check, coin

POCKETS = ((7, 2), (5, 5), (4, 10))


ALT = ("Three groups of coins, each coin marked with its value. (a) 7 coins of 2, in a row of 4 over a row of 3. "
       "(b) 5 coins of 5, a little bigger, in a row of 4 with 1 under it. (c) 4 coins of 10, the biggest, in one "
       "row.")


@figure("s3-tab-coins", size=(FULL, 1.5), panels=3, alt=ALT)
def coins(*panels):
    for p, (n, v) in zip(panels, POCKETS):
        kid(p)
        s = COIN_SIZE[v]
        for k in range(n):
            i, j = divmod(k, 4)
            coin(p, (j * (s + 0.1), -i * (s + 0.1)), v)
        check(f"coins of {v}", n * v, {2: 14, 5: 25, 10: 40}[v])
