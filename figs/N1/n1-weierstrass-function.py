"""N1, Chapter 14, fig:fs-weierstrass-function. Partial sums of Weierstrass's function W(x), the sum of
2^-k cos(3^k pi x) over k >= 0.

(a) The partial sums W_1, W_2 and W_3 (the first 1, 2 and 3 terms) on [0, 2]. (b) W_6. The terms after the sixth add
up to at most 2^-6 + 2^-7 + ... = 2^-5 = 0.03125, so W_6 is within 0.032 of W everywhere. Each new term adds three
times as many waves at half the height. The program checks the tail bound and the values at x = 0 and x = 1.
"""

import math

from mhb.figlib import FULL, figure, style


def W(n, x):
    return sum(math.cos(3 ** k * math.pi * x) / 2 ** k for k in range(n))


assert abs(sum(2.0 ** -k for k in range(6, 60)) - 2 ** -5) < 1e-15
assert abs(W(6, 0) - (2 - 2 ** -5)) < 1e-12 and abs(W(6, 1) + (2 - 2 ** -5)) < 1e-12
GRID = [i / 500 for i in range(1001)]
assert max(abs(W(12, x) - W(6, x)) for x in GRID) <= 2 ** -5


@figure("n1-weierstrass-function", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: a cosine wave on the interval from 0 to 2 and two curves that add smaller and faster waves to it. Right: a curve with waves on many scales, rough everywhere, from 2 at 0 down to -2 at 1 and back up to 2 at 2.")
def weier(a, b):
    for c in (a, b):
        c.axes(0, 2.1, -2.1, 2.1, xlabel="x", ylabel="", xticks=[1, 2], yticks=[-2, -1, 1, 2])
    for i, n in enumerate((1, 2, 3)):
        a.function(lambda x, n=n: W(n, x), 0, 2, n=150 * 3 ** (n - 1), color="accent", dash=style.SERIES_DASH[2 - i])
    a.caption = r"$W_1$, $W_2$, $W_3$"
    b.function(lambda x: W(6, x), 0, 2, n=6000, color="accent", width=style.VECTOR)
    b.caption = r"$W_6$, within $0.032$ of $W$"
