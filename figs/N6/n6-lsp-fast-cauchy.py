"""N6, Chapter 8, fig:lsp-fast-cauchy. A fast Cauchy sequence and its envelope.

h_1 is the indicator of [0, 1], and h_{k+1} - h_k = +1, -1, +1 times the indicator of I_1 = [1/4, 1/2],
I_2 = [1/2, 5/8] and I_3 = [5/16, 3/8], of lengths 2^(-k-1). So ||h_{k+1} - h_k||_1 = 2^(-k-1) <= 2^(-k). Left: h_1
to h_4, one row each. Right: |h_4| (solid, series1) and the envelope G_4 = |h_1| + sum_{j<4} |h_{j+1} - h_j| (dashed,
series2), which lies above it.

The program checks the lengths, the norms of the steps, and G_4 >= |h_k| for k <= 4 on a grid.
"""

from mhb.figlib import FULL, figure

INTERVALS = [(0.25, 0.5), (0.5, 0.625), (0.3125, 0.375)]
SIGNS = [1, -1, 1]
CUTS = sorted({0.0, 1.0} | {x for iv in INTERVALS for x in iv})


def ind(iv, x):
    return 1.0 if iv[0] <= x < iv[1] else 0.0


def h(k, x):
    v = 1.0 if 0 <= x < 1 else 0.0
    for j in range(k - 1):
        v += SIGNS[j] * ind(INTERVALS[j], x)
    return v


def G(x):
    return (1.0 if 0 <= x < 1 else 0.0) + sum(ind(iv, x) for iv in INTERVALS)


for k, (lo, hi) in enumerate(INTERVALS, start=1):
    assert abs((hi - lo) - 2 ** (-k - 1)) < 1e-12
N = 16000
GRID = [(i + 0.5) / N for i in range(N)]
for k in range(1, 4):
    step = sum(abs(h(k + 1, x) - h(k, x)) for x in GRID) / N
    assert abs(step - 2 ** (-k - 1)) < 1e-3 and step <= 2 ** (-k)
assert all(G(x) >= abs(h(k, x)) for x in GRID for k in range(1, 5))


def graph(fn, lift=0.0):
    pts = [(0.0, lift)]
    for a, b in zip(CUTS, CUTS[1:]):
        v = fn((a + b) / 2) + lift
        pts += [(a, v), (b, v)]
    pts.append((1.0, lift))
    return pts


ROW = 4.0

ALT = ("Two panels. Left: four step functions on the interval from 0 to 1, one above the other, labelled h1 to h4. "
       "h1 is 1 everywhere; h2 rises to 2 on the interval from 1/4 to 1/2; h3 also falls to 0 on the interval from "
       "1/2 to 5/8; h4 also rises to 3 on a short interval near 0.34. Right: the absolute value of h4 as a solid step "
       "function, and a dashed step function above it, which is 2 where h4 is 0.")


@figure("n6-lsp-fast-cauchy", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def fast_cauchy(left, right):
    left.path([(0, -0.3), (0, 4 * ROW - 0.4)], color="muted", width=0.4)
    for k in range(1, 5):
        base = (4 - k) * ROW
        left.path([(0, base), (1.05, base)], color="muted", width=0.4)
        left.path(graph(lambda x: h(k, x), base), color="series1", width=1.1)
        left.label((0, base + 0.5), f"h_{k}", pos="left", size="footnotesize")
    left.label((0.25, -0.1), "1/4", pos="below", size="scriptsize")
    left.label((0.5, -0.1), "1/2", pos="below", size="scriptsize")
    left.label((1, -0.1), "1", pos="below", size="scriptsize")
    left.caption = r"$h_1, \dots, h_4$"
    right.axes(0, 1.1, 0, 3.4, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], xticklabels=["1/4", "1/2", "1"],
               yticks=[1, 2, 3], over=0.12)
    right.path(graph(G), color="series2", width=1.1, dash="dashed")
    right.path(graph(lambda x: abs(h(4, x))), color="series1", width=1.1)
    right.caption = r"$|h_4|$ and $G_4$"
