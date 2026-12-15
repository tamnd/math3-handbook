"""N3, Chapter 12, fig:bv-cantor-function.

The Cantor function c on [0, 1]. It is 1/2 on [1/3, 2/3], 1/4 and 3/4 on the next two removed intervals, and so on.
The Cantor set C_4 of the fourth stage (16 intervals of length 3^(-4)) is drawn below the axis. The function rises
only on the Cantor set.

The method: the program computes c at the points j/3^7 from the ternary digits of j (digits 0 and 2 become binary
digits 0 and 1, and the first digit 1 ends the expansion with a binary 1). It checks the values on the first removed
intervals, that c is increasing, and the self-similarity c(x/3) = c(x)/2.
"""

from mhb.figlib import FULL, figure

K = 7
M = 3 ** K


def c(j):
    """The Cantor function at j/3^K, for 0 <= j <= 3^K."""
    if j == M:
        return 1.0
    digits = []
    for _ in range(K):
        digits.append(j % 3)
        j //= 3
    digits.reverse()
    v = 0.0
    for i, d in enumerate(digits):
        if d == 1:
            return v + 2.0 ** -(i + 1)
        v += (d // 2) * 2.0 ** -(i + 1)
    return v


PTS = [(j / M, c(j)) for j in range(M + 1)]
assert c(0) == 0 and c(M) == 1
assert c(M // 3) == 0.5 and c(2 * M // 3) == 0.5 and c(M // 9) == 0.25 and c(7 * M // 9) == 0.75
assert all(PTS[i + 1][1] >= PTS[i][1] for i in range(M))
assert all(abs(c(j) - 2 * c(j // 3)) < 1e-15 for j in range(0, M + 1, 9))


def stage(n):
    ivs = [(0.0, 1.0)]
    for _ in range(n):
        ivs = [p for lo, hi in ivs for p in ((lo, lo + (hi - lo) / 3), (hi - (hi - lo) / 3, hi))]
    return ivs


C4 = stage(4)
assert len(C4) == 16 and abs(sum(hi - lo for lo, hi in C4) - (2 / 3) ** 4) < 1e-12
ALT = ("An increasing staircase graph on [0, 1] from 0 to 1 with flat steps: one at height 1/2 over the middle third, "
       "two at heights 1/4 and 3/4, and more and more smaller steps. Below the axis, 16 short segments mark the "
       "fourth stage of the Cantor set.")


@figure("n3-bv-cantor-function", size=(FULL * 0.75, 2.5), aspect="auto", alt=ALT)
def cantor(a):
    a.axes(0, 1.05, -0.25, 1.08, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1], yticks=[0.25, 0.5, 0.75, 1],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"])
    a.polyline(PTS, color="series1", width=1.1)
    for lo, hi in C4:
        a.segment((lo, -0.2), (hi, -0.2), color="series2", width=1.6)
    a.label((1, -0.2), r"C_4", pos="right", size="footnotesize", color="series2")
    a.label((1, 1), r"c", pos="right", size="footnotesize", color="series1")
