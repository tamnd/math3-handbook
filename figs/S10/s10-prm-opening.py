"""S10, Chapter 7, fig:prm-opening. Two different factor trees of 360, one from 36 x 10 and one from 8 x 45. Both
end with the same primes: three 2s, two 3s and one 5."""

from mhb.figlib import FULL, figure
from _s10 import factor_tree

LEFT = {360: (36, 10), 36: (6, 6), 6: (2, 3), 10: (2, 5)}
RIGHT = {360: (8, 45), 8: (2, 4), 4: (2, 2), 45: (5, 9), 9: (3, 3)}


@figure("s10-prm-opening", size=(FULL, 2.9), alt="Two factor trees of 360. The left tree splits 360 into 36 and 10, then 36 into 6 and 6, each 6 into 2 and 3, and 10 into 2 and 5. The right tree splits 360 into 8 and 45, then 8 into 2 and 4, 4 into 2 and 2, and 45 into 5 and 9, then 9 into 3 and 3. The circled primes at the ends are the same in both trees: 2, 2, 2, 3, 3 and 5.")
def opening(c):
    a = factor_tree(c, 360, LEFT, at=(0, 0), dx=1.2, dy=0.78, shrink=0.5, size="small")
    b = factor_tree(c, 360, RIGHT, at=(4.15, 0), dx=0.9, dy=0.78, shrink=0.6, size="small")
    assert sorted(a) == sorted(b) == [2, 2, 2, 3, 3, 5]
