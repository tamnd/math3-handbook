"""D1, Chapter 3, fig:central-binomial. Row 20 of Pascal's triangle as a bar chart.

The bar at k has height binom(20, k); the middle bar binom(20, 10) = 184756 is the tallest, and a dashed line marks
the average height 2^20/21. The method: the program computes the row with math.comb, checks that it sums to 2^20,
that it rises strictly up to k = 10 and falls after, that the middle bar lies between 4^10/21 and 4^10, and that the
bars with k from 7 to 13 are the ones above the average.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

N = 20
ROW = [comb(N, k) for k in range(N + 1)]
assert sum(ROW) == 2 ** N and ROW[10] == 184756
assert all(ROW[k] < ROW[k + 1] for k in range(10)) and all(ROW[k] > ROW[k + 1] for k in range(10, 20))
AVG = 2 ** N / (N + 1)
assert 4 ** 10 / 21 <= ROW[10] <= 4 ** 10
assert [k for k in range(N + 1) if ROW[k] > AVG] == list(range(7, 14))

ALT = ("A bar chart with 21 bars for k = 0 to 20. The bars rise from height 1 to the tallest bar 184756 at k = 10 "
       "and fall again, symmetric about the middle. A dashed horizontal line at height 49932 crosses the bars; the "
       "bars for k from 7 to 13 rise above it.")

W, U = 0.2, 2.2 / 184756            # width of a bar slot in inches, inches per unit of height


@figure("d1-central-binomial", size=(FULL * 0.85, 2.7), alt=ALT)
def central(c):
    for k, h in enumerate(ROW):
        c.polygon([(k * W + 0.02, 0), (k * W + W - 0.02, 0), (k * W + W - 0.02, h * U), (k * W + 0.02, h * U)],
                  color="accent" if k == 10 else "muted", width=0.5,
                  fill=tint("accent", 0.4) if k == 10 else tint("accent", 0.8))
        if k % 2 == 0:
            c.label((k * W + W / 2, 0), str(k), pos="below", size="footnotesize")
    c.segment((0, 0), ((N + 1) * W, 0), color="ink", width=0.5)
    c.segment((-0.05, AVG * U), ((N + 1) * W + 0.05, AVG * U), color="ink", width=0.8, dash="dashed")
    c.label(((N + 1) * W + 0.05, AVG * U), r"2^{20}/21 \approx 49\,932", pos="right", size="footnotesize")
    c.label((10 * W + W / 2, ROW[10] * U), r"\tbinom{20}{10} = 184\,756", pos="above", size="footnotesize")
    c.label(((N + 1) * W / 2, -0.17), "k", pos="below", size="footnotesize")
