"""C6, Chapter 1, fig:ltis-convolution. One output value of a convolution as a sum of products under the reversed
response.

The input is x = (1, 3, 2, 0, 2, 3, 1) from the time 0 and the response is h = (1, 0.75, 0.5, 0.25). The program
checks the sums y[2] = 4.75 and y[5] = 5 that the figure marks."""

from mhb.figlib import FULL, figure

from _ltis import Ax, convolve

X, H = [1, 3, 2, 0, 2, 3, 1], [1, 0.75, 0.5, 0.25]
Y = convolve(X, H)


def at(n):
    return sum(X[k] * H[n - k] for k in range(len(X)) if 0 <= n - k < len(H))


assert all(abs(at(n) - Y[n]) < 1e-12 for n in range(len(Y)))
assert at(2) == 4.75 and at(5) == 5.0

ALT = ("Two columns with three plots each. On top is the input 1, 3, 2, 0, 2, 3, 1. In the middle is the response "
       "1, 0.75, 0.5, 0.25 written backward, which ends at the time 2 on the left and at the time 5 on the right. A "
       "light band shows the four times that it covers. At the bottom is the output, with the value 4.75 at the time "
       "2 marked on the left and the value 5 at the time 5 marked on the right.")
W, COL = 2.05, 2.75


@figure("c6-ltis-convolution", size=(FULL, 2.9), aspect="auto", alt=ALT)
def convolution(c):
    c.view(-0.35, COL + W + 0.35, -0.2, 2.75)
    for j, n in enumerate((2, 5)):
        left = j * COL
        ticks = [(k, "") for k in range(0, 10)]
        named = [(k, str(k) if k in (0, 5, n) else "") for k in range(0, 10)]
        top = Ax(c, (-1.6, 9.8), (0, 3.2), W, 0.62, left=left, low=2.0, bare=True, xticks=ticks, xlabel="k")
        mid = Ax(c, (-1.6, 9.8), (0, 1.1), W, 0.5, left=left, low=1.15, bare=True, xticks=ticks, xlabel="k")
        out = Ax(c, (-1.6, 9.8), (0, 5.6), W, 0.75, left=left, low=0.0, bare=True, xticks=named, xlabel="n")
        a, b = top(n - 3.4, 0)[0], top(n + 0.4, 0)[0]
        c.region([(a, 1.1), (b, 1.1), (b, 2.68), (a, 2.68)], color="accent")
        top.stems([(k, v) for k, v in enumerate(X)])
        mid.stems([(n - i, v) for i, v in enumerate(H)], color="accent")
        out.stems([(k, v) for k, v in enumerate(Y) if k != n], color="muted")
        out.stems([(n, Y[n])], color="accent", r=2.2, width=1.2)
        c.label(top(9.8, 2.7), "x[k]", pos="left", size="footnotesize")
        c.label(mid(9.8, 0.85), f"h[{n}-k]", pos="left", size="footnotesize", color="accent")
        c.label(out(n, Y[n]), f"y[{n}]={Y[n]:g}", pos="above", size="scriptsize", color="accent")
