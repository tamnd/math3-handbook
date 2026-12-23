"""T3, Chapter 8, fig:ansg-ranges. Four bounds for the modulus q, with logarithmic scales for log x and for log q.

The program checks the values at x = 10^10 and the place x = 10^32 where the two lower curves cross."""
from math import exp, log, log10, sqrt

from mhb.figlib import FULL, figure

L10 = 10 * log(10)
assert abs(exp(sqrt(L10)) - 121) < 0.5 and abs(L10 ** 2 - 530.2) < 0.1
f = lambda u: u / 2                                                      # noqa: E731
g = lambda u: log10(2 * u * log(10))                                     # noqa: E731
U = [1 + k / 60 for k in range(301)]
cross = [u for u, w in zip(U, U[1:]) if g(u) > f(u) and g(w) <= f(w)]
assert len(cross) == 1 and abs(10 ** cross[0] / log(10) - 32) < 1.5
ALT = ("Logarithmic scales for log x from 10 to a million, and for log q. The solid line q = x and the dashed line for "
       "the root of x are parallel, close together and steep. The line for e to the root of log x has half the slope. "
       "The dotted curve for the square of log x is almost flat and lies lowest at the right.")


@figure("t3-ansg-ranges", size=(FULL * 0.85, 2.9), aspect="auto", alt=ALT)
def ranges(c):
    powers = [f"10^{{{k}}}" for k in range(1, 7)]
    c.axes(1, 6, 0, 6, xlabel=r"\log x", ylabel=r"\log q", xticks=range(1, 7), xticklabels=powers, yticks=range(0, 7),
           yticklabels=["1"] + powers, origin=(1, 0), over=0.25, zero="")
    c.curve([(1, 1), (6, 6)], color="series1", width=1.2)
    c.curve([(1, 1 - log10(2)), (6, 6 - log10(2))], color="series2", dash="dashed", width=1.2)
    c.curve([(1, f(1)), (6, f(6))], color="series3", dash="dash dot", width=1.2)
    c.curve([(u, g(u)) for u in U[::5]], color="ink", dash="dotted", width=1.2)
    c.label((4, 4), "q = x", pos="above left", size="footnotesize", gap=3)
    c.label((4.2, 4.2 - log10(2)), r"q = \sqrt{x}", pos="below right", size="footnotesize", gap=3)
    c.label((4.9, 2.45), r"q = e^{\sqrt{\log x}}", pos="above left", size="footnotesize", gap=3)
    c.label((5, g(5)), r"q = \log^2 x", pos="below", size="footnotesize", gap=4)
