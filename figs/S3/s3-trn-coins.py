"""S3, Chapter 4, fig:trn-coins. The same money in two ways: (a) Kim's 5 coins of 10; (b) Ben's 10 coins of 5. Both are worth 50.

Method: coin() of the kit in rows of 5, with the sizes of the kit so the coins of 10 are a little bigger. The code checks that both are worth 50.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import COIN_SIZE, check, coin

POCKETS = ((5, 10), (10, 5))


ALT = ("(a) Kim: 5 coins of 10 in one row. (b) Ben: 10 coins of 5 in 2 rows of 5. The coins of 10 are a little "
       "bigger.")


@figure("s3-trn-coins", size=(FULL, 1.6), panels=2, alt=ALT)
def coins(a, b):
    for p, (n, v), who in zip((a, b), POCKETS, ("Kim", "Ben")):
        kid(p)
        s = COIN_SIZE[v]
        for k in range(n):
            i, j = divmod(k, 5)
            coin(p, (j * (s + 0.1), -i * (s + 0.1)), v)
        check(f"{who}'s money", n * v, 50)
        p.caption = f"{who}"
