"""C9, Chapter 1, fig:secd-biased. The distance of a biased pad from uniform against its length.

For n independent bits with P(1) = 0.6 the program computes the total variation distance from n fair bits, by the
law of the number of ones. It asserts 0.1, 0.256150, 0.685472 and 0.845593 for 1, 10, 100 and 200 bits, and that
the hybrid bound n/10 holds for every n.
"""

from math import exp, fsum, lgamma, log

from mhb.figlib import figure, style


def ones(n, p):
    return [exp(lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1) + j * log(p) + (n - j) * log(1 - p))
            for j in range(n + 1)]


def distance(n):
    return fsum(max(0.0, a - b) for a, b in zip(ones(n, 0.6), ones(n, 0.5)))


D = {n: distance(n) for n in range(1, 201)}
for n, want in ((1, 0.1), (10, 0.256150), (100, 0.685472), (200, 0.845593)):
    assert abs(D[n] - want) < 5e-7
assert all(D[n] <= n / 10 + 1e-9 for n in D) and D[44] < 0.5 < D[45]

ALT = ("A curve over the length from 1 to 200 bits. It starts at 0.1, rises fast, and bends toward 1. Dots mark "
       "0.256 at 10 bits, 0.685 at 100 bits and 0.846 at 200 bits. A dashed line, the bound n over 10, leaves the "
       "picture at 10 bits.")


@figure("c9-secd-biased", size=(4.4, 2.3), aspect="auto", alt=ALT)
def biased(c):
    c.axes(0, 210, 0, 1.08, xlabel="n", ylabel=r"\Delta", xticks=(10, 50, 100, 150, 200), yticks=(0.5, 1), zero="0",
           over=0.0)
    c.segment((0, 1), (210, 1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (10, 1), color="ink", width=style.CTRL, dash="dashed")
    c.label((9, 0.86), "n/10", pos="right", size="footnotesize", gap=5)
    c.curve([(n, D[n]) for n in D])
    for n, pos in ((10, "below right"), (100, "below right"), (200, "below")):
        c.point((n, D[n]), f"{D[n]:.3f}", pos=pos, color="ink", size="footnotesize")
