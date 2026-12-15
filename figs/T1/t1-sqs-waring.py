"""T1, Chapter 6, fig:sqs-waring. The least number of positive cubes with sum n, for n < 250.

Only 23 = 2 * 8 + 7 * 1 and 239 = 2 * 64 + 4 * 27 + 3 * 1 need nine cubes. Ten numbers below 250 need eight: 15, 22,
50, 114, 167, 175, 186, 212, 231 and 238. The program computes the least numbers by dynamic programming and checks the
lists and the two representations.
"""

from mhb.figlib import FULL, figure

N = 249
CUBES = [k ** 3 for k in range(1, 7)]
LEAST = [0] * (N + 1)
for n in range(1, N + 1):
    LEAST[n] = min(LEAST[n - c] + 1 for c in CUBES if c <= n)
assert [n for n in range(1, N + 1) if LEAST[n] == 9] == [23, 239]
assert [n for n in range(1, N + 1) if LEAST[n] == 8] == [15, 22, 50, 114, 167, 175, 186, 212, 231, 238]
assert 2 * 8 + 7 == 23 and 2 * 64 + 4 * 27 + 3 == 239 and max(LEAST) == 9

ALT = ("Dots of the least number of positive cubes that add up to n, for n from 1 to 249, with heights from 1 to "
       "9. Most dots lie at heights 3 to 6. Ten dots lie at height 8, and only two, at n = 23 and n = 239, reach "
       "height 9; these two are orange and labelled.")


@figure("t1-sqs-waring", size=(FULL, 1.8), alt=ALT, aspect="auto")
def dots(c):
    c.axes(0, N + 4, 0, 10.2, xlabel="n", ylabel="\\text{cubes}", xticks=[1, 50, 100, 150, 200, 249],
           yticks=[1, 3, 5, 7, 9], over=0.6)
    c.segment((0, 9), (N + 2, 9), color="light", width=0.4, dash="dashed")
    for n in range(1, N + 1):
        hot = LEAST[n] == 9
        c.point((n, LEAST[n]), color="series2" if hot else "series1", r=1.3 if hot else 0.8)
    for n in (23, 239):
        c.label((n, 9), str(n), pos="above", size="scriptsize", color="series2", math=False)
