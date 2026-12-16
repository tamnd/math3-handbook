"""P2, Chapter 7, fig:conj-bvm (09-conj-large-samples.md). The posterior approaches a normal law.

From the uniform prior, 6 successes in 20 give Beta(7, 15) and 60 in 200 give Beta(61, 141). Beside each, the normal
law N(p_hat, p_hat (1 - p_hat) / n) with p_hat = 0.3. The program asserts that the largest gap between the two
densities, relative to the peak of the normal density, falls from above 0.1 at n = 20 to below 0.05 at n = 200.
"""

import math

from conjkit import beta_pdf, graph, norm_pdf

from mhb.figlib import FULL, figure, style


def gap(k, n):
    s = math.sqrt(0.3 * 0.7 / n)
    xs = [i / 2000 for i in range(1, 2000)]
    return max(abs(beta_pdf(x, 1 + k, 1 + n - k) - norm_pdf(x, 0.3, s)) for x in xs) / norm_pdf(0.3, 0.3, s)


assert gap(6, 20) > 0.1 and gap(60, 200) < 0.05

ALT = ("Two panels. Left, over p from 0 to 0.8, a solid skewed hump peaking near 0.3 beside a dashed symmetric bell. "
       "Right, over p from 0.15 to 0.45, a solid narrow peak and a dashed bell that almost coincide.")


def panel(ax, k, n, x0, x1, ymax, xt, yt):
    s = math.sqrt(0.3 * 0.7 / n)
    ax.axes(x0, x1, 0, ymax, xlabel="p", ylabel="", xticks=xt, yticks=yt, origin=(x0, 0), zero="",
            over=0.02 * (x1 - x0))
    ax.curve(graph(lambda p: norm_pdf(p, 0.3, s), x0, x1), color="ink", width=style.VECTOR, dash="dashed")
    ax.curve(graph(lambda p: beta_pdf(p, 1 + k, 1 + n - k), x0, x1), color="accent", width=style.CURVE)


@figure("p2-conj-bvm", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def bvm(a, b):
    panel(a, 6, 20, 0, 0.8, 4.6, [0, 0.3, 0.6], [2, 4])
    a.caption = "6 successes in 20 trials"
    panel(b, 60, 200, 0.15, 0.45, 13.5, [0.2, 0.3, 0.4], [5, 10])
    b.caption = "60 successes in 200 trials"
