"""P2, Chapter 5, fig:cint-clopper (04-cint-proportion.md). The two binomial tails that fix the exact limits.

For x = 7 of n = 20, the lower Clopper-Pearson limit solves P_p(X >= 7) = 0.025 and the upper limit solves
P_p(X <= 7) = 0.025. The program solves both by bisection on exact binomial sums, asserts the limits 0.154 and 0.592,
and draws the two laws as bars (100 times higher, with the tick labels in probabilities), with the tails of mass 0.025 in the accent colour.
"""

import math

from mhb.figlib import FULL, figure, style

N, X, ALPHA = 20, 7, 0.05


def pmf(k, p):
    return math.comb(N, k) * p ** k * (1 - p) ** (N - k)


def upper_tail(p):
    return sum(pmf(k, p) for k in range(X, N + 1))


def lower_tail(p):
    return sum(pmf(k, p) for k in range(0, X + 1))


def solve(f, target, increasing):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if (f(mid) < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


PL = solve(upper_tail, ALPHA / 2, True)
PU = solve(lower_tail, ALPHA / 2, False)
assert round(PL, 3) == 0.154 and round(PU, 3) == 0.592
assert abs(upper_tail(PL) - 0.025) < 1e-9 and abs(lower_tail(PU) - 0.025) < 1e-9

ALT = ("Two bar charts of binomial probabilities for 0 to 20 successes. Left, under p equal to 0.154, the bars peak "
       "near 3, and the bars from 7 up are shaded and hold 0.025. Right, under p equal to 0.592, the bars peak near "
       "12, and the bars up to 7 are shaded and hold 0.025.")


def bars(a, p, shade):
    a.axes(-0.5, 20.5, 0, 27, xlabel="k", ylabel="", xticks=[0, 7, 10, 20], yticks=[10, 20],
           yticklabels=["0.1", "0.2"],
           origin=(-0.5, 0), zero="", over=0.8)
    for k in range(N + 1):
        h = 100 * pmf(k, p)
        col = "accent" if shade(k) else "light"
        a.region([(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, h), (k - 0.4, h)], color=col, k=style.REGION_STRONG,
                 edge=col, width=style.CTRL)


@figure("p2-cint-clopper", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def clopper(a, b):
    bars(a, PL, lambda k: k >= X)
    a.caption = r"$p = 0.154$: $P(X \ge 7) = 0.025$"
    bars(b, PU, lambda k: k <= X)
    b.caption = r"$p = 0.592$: $P(X \le 7) = 0.025$"
