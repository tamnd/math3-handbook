"""N6, Chapter 7, fig:fub-binary-digits. The first three binary digits as functions on [0, 1).

The digit d_k(x) is the k-th binary digit of x, the integer part of 2^k x minus twice the integer part of
2^(k-1) x. It is 0 on 2^(k-1) intervals of length 2^(-k) and 1 on the 2^(k-1) intervals between them. Each digit is
1 on half of [0, 1). The set {d_1 = a, d_2 = b, d_3 = c} is one interval of length 1/8 for each choice of a, b, c,
so the three digits are independent fair coins under Lebesgue measure.

The program checks on a grid of 8000 points that each of the eight sets has measure 1/8.
"""

from mhb.figlib import FULL, figure


def digit(k, x):
    return int(2 ** k * x) - 2 * int(2 ** (k - 1) * x)


N = 8000
count = {}
for i in range(N):
    x = (i + 0.5) / N
    key = tuple(digit(k, x) for k in (1, 2, 3))
    count[key] = count.get(key, 0) + 1
assert len(count) == 8 and all(v == N // 8 for v in count.values())

ALT = ("Three panels, each a step function on [0, 1) with values 0 and 1. The first is 0 on the left half and 1 on "
       "the right half. The second alternates on quarters: 0, 1, 0, 1. The third alternates on eighths.")


@figure("n6-fub-binary-digits", size=(FULL, 1.3), panels=3, share=False, aspect="auto", alt=ALT)
def digits(*ps):
    for k, p in enumerate(ps, start=1):
        p.axes(0, 1.0, 0, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"],
               yticks=[1], over=0.12)
        n = 2 ** k
        for j in range(n):
            v = j % 2
            p.segment((j / n, v), ((j + 1) / n, v), color="accent", width=1.4)
            p.point((j / n, v), color="accent", r=1.3)
            p.point(((j + 1) / n, v), color="accent", hollow=True, r=1.3)
        p.caption = f"$d_{k}$"
