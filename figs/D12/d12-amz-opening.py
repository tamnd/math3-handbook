"""D12, Chapter 1, fig:amz-opening. The cost of each of 64 appends to a doubling array, and the running mean.

An append to an array with n items and capacity c costs 1 step when n < c. When n = c it moves the n items to a block
of size 2c (or 1 when c = 0) and costs n + 1 steps. The upper panel shows the cost of each append, the lower one the
mean cost of the first i appends. The program checks the costs against the rule of the text (append i costs i when
i - 1 is 0 or a power of 2, and 1 otherwise) and checks that the mean stays below 3 (Theorem amz-dynamic-array).
"""

from mhb.figlib import FULL, figure

N = 64
COST, MEAN = [], []
n = cap = total = 0
for i in range(1, N + 1):
    k = 1
    if n == cap:
        k += n
        cap = max(1, 2 * cap)
    n += 1
    total += k
    COST.append(k)
    MEAN.append(total / i)
for i, k in enumerate(COST, start=1):
    p = i - 1
    assert k == (i if p == 0 or p & (p - 1) == 0 else 1)
assert max(MEAN) < 3 and total == 127 and abs(max(MEAN) - 32 / 11) < 1e-12

S = 1 / 12          # the scale of the upper panel: a cost of 12 is one unit
Y0 = 3.9            # the base line of the upper panel
ALT = ("Two panels over the appends 1 to 64. The upper panel has a bar for the cost of each append: most bars have "
       "height 1, and tall bars of heights 2, 3, 5, 9, 17 and 33 stand at the appends 2, 3, 5, 9, 17 and 33. The "
       "lower panel shows the mean cost of the first i appends. It jumps up at each tall bar, falls slowly after "
       "it, and stays under a dashed line at height 3.")


@figure("d12-amz-opening", size=(FULL, 2.9), alt=ALT, aspect="auto")
def opening(c):
    c.axes(0, 66, Y0, Y0 + 34 * S, xlabel="", ylabel="", origin=(0, Y0), xticks=(),
           yticks=[Y0 + 10 * S, Y0 + 20 * S, Y0 + 30 * S], yticklabels=["10", "20", "30"], over=0.15)
    for i, k in enumerate(COST, start=1):
        c.polygon([(i - 0.4, Y0), (i + 0.4, Y0), (i + 0.4, Y0 + k * S), (i - 0.4, Y0 + k * S)], fill="series1",
                  color=None)
    c.text((40, Y0 + 30 * S), "cost of append i", pos="right")
    c.axes(0, 66, 0, 3.3, xlabel="i", ylabel="", xticks=[1, 16, 32, 48, 64], yticks=[1, 2, 3], over=0.15)
    c.path([(i, m) for i, m in enumerate(MEAN, start=1)], color="series2", width=1.0)
    c.segment((0, 3), (66, 3), color="muted", width=0.6, dash="dashed")
    c.text((40, 1.35), "mean cost of appends 1 to i", pos="right", color="series2")
