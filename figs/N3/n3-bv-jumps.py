"""N3, Chapter 12, fig:bv-jumps.

The increasing function f(x) = x/2 + sum of 2^(-n) over the n >= 2 with 1/n <= x, on [0, 1]. It jumps by 2^(-n) at
1/n, and its continuous part is g(x) = x/2 (dashed). Filled dots mark f(1/n) and hollow dots the left limits
f(1/n -) for n = 2, ..., 7. The jumps add up to 1/2, so f(1) = 1, and f is continuous at 0.

The method: the program builds the pieces between the jumps for n up to 40, checks that the jump at 1/n is 2^(-n),
and checks f(1) = 1 and f(x) - x/2 <= 2^(1-N) for x < 1/N.
"""

from mhb.figlib import FULL, figure

NMAX = 40


def f(x):
    return x / 2 + sum(2.0 ** -n for n in range(2, NMAX + 1) if 1 / n <= x + 1e-15)


def left(n):
    return 1 / (2 * n) + sum(2.0 ** -m for m in range(n + 1, NMAX + 1))


assert abs(f(1.0) - (1 - 2.0 ** -NMAX)) < 1e-15
for n in range(2, 10):
    assert abs(f(1 / n) - left(n) - 2.0 ** -n) < 1e-15
for N in range(2, 12):
    assert f(1 / N - 1e-9) - (1 / N - 1e-9) / 2 <= 2.0 ** (1 - N)
PIECES = [[(1 / (n + 1), f(1 / (n + 1))), (1 / n, left(n))] for n in range(2, NMAX)]
PIECES.append([(0.5, f(0.5)), (1.0, f(1.0))])
ALT = ("A staircase-like increasing graph on [0, 1] made of short rising segments with upward jumps at 1/2, 1/3, "
       "1/4 and so on; the jumps get smaller and crowd towards 0. A dashed line y = x/2 runs below it.")


@figure("n3-bv-jumps", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def jumps(a):
    a.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="", xticks=[0.25, 0.5, 0.75, 1],
           yticks=[0.25, 0.5, 0.75, 1])
    a.segment((0, 0), (1, 0.5), color="series2", width=0.8, dash="dashed")
    a.label((1, 0.5), r"g", pos="right", size="footnotesize", color="series2")
    for pc in PIECES:
        a.segment(pc[0], pc[1], color="series1", width=1.1)
    for n in range(2, 8):
        a.point((1 / n, left(n)), hollow=True, r=1.3, color="series1")
        a.point((1 / n, f(1 / n)), r=1.3, color="series1")
    a.label((1, 1), r"f", pos="right", size="footnotesize", color="series1")
