"""P2, Chapter 7, fig:conj-priors (07-conj-priors.md). Three priors, two sample sizes.

The priors Beta(1, 1), Beta(1/2, 1/2) and Beta(10, 10) are updated with 4 successes in 5 trials and with 70 in 100.
The program asserts the posterior means and the 95% equal-tailed intervals of ex:conj-sensitivity.
"""

from conjkit import beta_pdf, beta_q, graph

from mhb.figlib import FULL, figure, style

PRIORS = [(1, 1), (0.5, 0.5), (10, 10)]
DASH = ["solid", "dashed", "dotted"]
CASES = {(4, 5): ([0.714, 0.750, 0.560], [(0.36, 0.96), (0.37, 0.98), (0.37, 0.74)]),
         (70, 100): ([0.696, 0.698, 0.667], [(0.60, 0.78), (0.61, 0.78), (0.58, 0.75)])}
for (k, n), (means, ints) in CASES.items():
    for (a0, b0), m, (lo, hi) in zip(PRIORS, means, ints):
        a, b = a0 + k, b0 + n - k
        assert round(a / (a + b), 3) == m
        assert round(beta_q(0.025, a, b), 2) == lo and round(beta_q(0.975, a, b), 2) == hi

ALT = ("Two panels over p from 0 to 1, each with three curves. Left, after 4 of 5, a solid curve peaks at 0.8, a "
       "dashed curve near 0.88 and a dotted curve near 0.56. Right, after 70 of 100, the solid and the dashed curve "
       "coincide in a narrow peak at 0.7, and the dotted peak lies a little to the left.")


def panel(ax, k, n, ymax, yt):
    ax.axes(0, 1, 0, ymax, xlabel="p", ylabel="", xticks=[0, 0.5, 1], yticks=yt, origin=(0, 0), zero="",
            over=0.05)
    for (a0, b0), d in zip(PRIORS, DASH):
        col = "accent" if d == "solid" else "ink"
        ax.curve(graph(lambda p: beta_pdf(p, a0 + k, b0 + n - k), 0.001, 0.999, 400), color=col,
                 width=style.CURVE if d == "solid" else style.VECTOR, dash=d)


@figure("p2-conj-priors", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def priors(a, b):
    panel(a, 4, 5, 4.5, [1, 2, 3, 4])
    a.caption = "4 successes in 5 trials"
    panel(b, 70, 100, 10, [4, 8])
    b.caption = "70 successes in 100 trials"
