"""N13, Chapter 9, fig:hwt-means. The weight |x|^(1/2) and its dual weight |x|^(-1/2) on [0, 1] with their means.

The program computes the means 2/3 and 2 by the midpoint rule after the substitution x = s^4, and the product 4/3.
"""

from mhb.figlib import FULL, figure

N = 20000


def mean(a):
    return sum(((i + 0.5) / N) ** (4 * a + 3) * 4 / N for i in range(N))


A, B = mean(0.5), mean(-0.5)
assert abs(A - 2 / 3) < 1e-6 and abs(B - 2) < 1e-6 and abs(A * B - 4 / 3) < 1e-6

ALT = ("Two panels over the interval from 0 to 1. Left: the curve of the square root rises from 0 to 1, with a dashed line at the "
       "height 2/3. Right: the curve 1 over the square root falls from infinity to 1, with a dashed line at the height 2.")


@figure("n13-hwt-means", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def means(left, right):
    for c, a, m, top, tex in ((left, 0.5, 2 / 3, 1.2, r"\tfrac23"), (right, -0.5, 2, 4.4, "2")):
        lo = 0.0 if a > 0 else top ** -2
        xs = [lo + (1 - lo) * (i / 120) ** 2 for i in range(121)]
        pts = [(x, x ** a if x > 0 else 0.0) for x in xs]
        c.region([(0, 0)] + ([] if a > 0 else [(0, top)]) + pts + [(1, 0)], color="ink", k=0.9)
        c.axes(0, 1, 0, top, xlabel="x", ylabel="", xticks=[1], yticks=[m, 1] if a > 0 else [1, 2, 3, 4],
               yticklabels=[tex, "1"] if a > 0 else ["1", "2", "3", "4"], origin=(0, 0), zero="0", over=0.12)
        c.path([(0, m), (1, m)], color="ink", width=0.9, dash="dashed")
        c.curve(pts, color="accent", width=1.4)
    left.caption = r"$w = |x|^{1/2}$ with the mean $\frac23$"
    right.caption = r"$v = |x|^{-1/2}$ with the mean $2$"
