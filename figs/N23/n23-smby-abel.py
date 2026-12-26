r"""N23, Chapter 3, fig:smby-abel. The functions f_s(x) = sum (-1)^(n-1) n^(-s) x^n on [0, 1) for s = 1/2, 0, -1, -3.

For s = 0, -1, -3 they are x/(1 + x), x/(1 + x)^2 and x(1 - 4x + x^2)/(1 + x)^4. For s = 1/2 the program uses the binomial
means of the partial sums (the method of Euler), which converge fast on [0, 1]. The values at x = 1 are the Abel sums
0.6049, 1/2, 1/4 and -1/8. The program checks the formulas against the series at x = 0.7.
"""

import math

from mhb.figlib import FULL, figure


def half(x):
    """The Euler transform of sum (-1)^(n-1) n^(-1/2) x^n with 40 terms."""
    terms = [(-1) ** n * x ** (n + 1) / math.sqrt(n + 1) for n in range(41)]
    sums = [math.fsum(terms[: n + 1]) for n in range(41)]
    return math.fsum(math.comb(40, k) * s for k, s in enumerate(sums)) / 2**40


CURVES = [(half, 0.5, 0.6048986434, "series1"), (lambda x: x / (1 + x), 0, 0.5, "series2"),
          (lambda x: x / (1 + x) ** 2, -1, 0.25, "series3"),
          (lambda x: x * (1 - 4 * x + x * x) / (1 + x) ** 4, -3, -0.125, "accent")]
for _f, _s, _end, _ in CURVES:
    assert abs(math.fsum((-1) ** (n - 1) * n ** -_s * 0.7**n for n in range(1, 400)) - _f(0.7)) < 1e-9
    assert abs(_f(1) - _end) < 1e-9

ALT = ("Four curves over the interval from 0 to 1, which start at the origin. The first two rise to the heights 0.605 and "
       "1/2 at x = 1. The third one rises and becomes flat at the height 1/4. The fourth one rises a little, turns down and "
       "goes to -1/8. A dot marks the end of each curve.")


@figure("n23-smby-abel", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def abel(c):
    c.axes(0, 1.0, -0.2, 0.66, xlabel="x", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[-0.125, 0, 0.25, 0.5], yticklabels=[r"-\tfrac18", "0", r"\tfrac14", r"\tfrac12"], over=0.04, zero="",
           origin=(0, -0.2))
    c.segment((0, 0), (1, 0), color="muted", width=0.5)
    c.segment((1, -0.2), (1, 0.64), color="muted", width=0.5)
    for f, s, end, col in CURVES:
        c.curve([(i / 100, f(i / 100)) for i in range(101)], color=col, width=1.1)
        c.point((1, end), color=col, r=2.0)
        name = r"\tfrac12" if s == 0.5 else str(s)
        c.label((1, end), f"s = {name}", pos="right", size="scriptsize", color=col, gap=5)
