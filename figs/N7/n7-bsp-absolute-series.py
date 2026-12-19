"""N7, Chapter 1, fig:bsp-absolute-series. The partial sums of an absolutely convergent series in C[0, 1].

The terms are u_k(x) = (x/2)^k for k >= 0, with sup norms 2^(-k). The sum is f(x) = 2/(2 - x), and the partial sum
s_n = u_0 + ... + u_n has the sup distance 2^(-n) from f, reached at x = 1. This equals the bound by the tail
2^(-n-1) + 2^(-n-2) + ... of the norms, so the bound of the test is exact here. The program checks both on a grid.
"""

from mhb.figlib import figure


def f(x):
    return 2 / (2 - x)


def s(n, x):
    return sum((x / 2) ** k for k in range(n + 1))


GRID = [i / 2000 for i in range(2001)]
for n in range(6):
    err = max(f(x) - s(n, x) for x in GRID)
    tail = sum(2.0 ** -k for k in range(n + 1, 80))
    assert abs(err - 2.0 ** -n) < 1e-12 and abs(tail - 2.0 ** -n) < 1e-12
    assert abs(f(1) - s(n, 1) - 2.0 ** -n) < 1e-12

ALT = ("On the interval from 0 to 1, the increasing curve f(x) = 2/(2 - x) from height 1 to height 2, and below it the "
       "partial sums s_0 = 1, s_1, s_2 and s_3, which climb towards it. At x = 1 they have the heights 1, 1.5, 1.75 "
       "and 1.875, and the gap to f is largest there.")


@figure("n7-bsp-absolute-series", size=(3.4, 2.0), aspect="auto", alt=ALT)
def absolute_series(c):
    c.axes(0, 1.1, 0.8, 2.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 1.5, 2], origin=(0, 0.8), over=0.06)
    c.function(f, 0, 1, n=200, color="accent", width=1.2)
    for n in range(4):
        c.function(lambda x, n=n: s(n, x), 0, 1, n=100, color="ink", width=0.8, dash="dashed" if n % 2 else "solid")
        c.label((1, s(n, 1)), f"s_{n}", pos="right", size="scriptsize", gap=2)
    c.label((1, f(1)), "f", pos="right", size="scriptsize", color="accent", gap=2)
