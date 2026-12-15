"""S22, Chapter 8, fig:sdi-sqrt (03-sdi-proportion.md).

The standard error sqrt(p(1 - p)/n) of a sample proportion with p = 0.5, as a function of the sample size n. Four
times the sample gives half the error: n = 100, 400 and 1600 give 0.05, 0.025 and 0.0125.
"""
import math

from mhb.figlib import FULL, figure


def se(n, p=0.5):
    return math.sqrt(p * (1 - p) / n)


MARKS = [(100, 0.05), (400, 0.025), (1600, 0.0125)]
assert all(abs(se(n) - v) < 1e-12 for n, v in MARKS)


@figure("s22-sdi-sqrt", size=(FULL, 2.0), aspect="auto", alt="A decreasing curve of the standard error against the sample size from 25 to 2000. Marked points: 0.05 at n = 100, 0.025 at n = 400 and 0.0125 at n = 1600. Each time the sample is four times larger, the error is half as large.")
def sqrt_law(c):
    # x is n / 100 and y is 100 SE, so that both axes have numbers near 1 to 20
    c.axes(0, 20, 0, 10, xticks=[4, 8, 12, 16, 20], yticks=[1.25, 2.5, 5, 7.5, 10],
           xticklabels=["400", "800", "1200", "1600", "2000"], yticklabels=["0.0125", "0.025", "0.05", "0.075", "0.1"],
           xlabel="n", ylabel=r"\mathrm{SE}", over=0.5)
    c.function(lambda x: 100 * se(100 * x), 0.25, 20, n=400, color="accent")
    for n, v in MARKS:
        c.segment((n / 100, 0), (n / 100, 100 * v), color="muted", dash="dashed")
        c.segment((0, 100 * v), (n / 100, 100 * v), color="muted", dash="dashed")
        c.point((n / 100, 100 * v), color="accent", r=2.2)
