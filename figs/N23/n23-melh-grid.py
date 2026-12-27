"""N23, Chapter 11, fig:melh-grid. The trapezoidal rule in ln x for Gamma(1/2) against the midpoint rule in x.

The integrand in u = ln x is F(u) = exp(u/2 - exp(u)). The program checks the errors of the table in the text for h = 1 and h = 1/2, and
that the error of the midpoint rule for exp(-x) x^(-1/2) on [0, 50] falls like the square root of the step.
"""

import math

from mhb.figlib import FULL, figure

EXACT = math.sqrt(math.pi)


def F(u):
    return math.exp(u / 2 - math.exp(u))


def log_rule(n):
    h = 68 / (n - 1)
    return h, abs(h * math.fsum(F(-64 + k * h) for k in range(n)) - EXACT)


def mid_rule(n):
    h = 50 / n
    return abs(h * math.fsum(math.exp(-(k + 0.5) * h) / math.sqrt((k + 0.5) * h) for k in range(n)) - EXACT)


NS = [18, 24, 32, 42, 52, 62, 69, 80, 92, 104, 116, 126, 137]
LOG = [log_rule(_n)[1] for _n in NS]
MID = [mid_rule(_n) for _n in NS]
assert abs(log_rule(69)[0] - 1) < 1e-12 and abs(log_rule(69)[1] / 1.37e-4 - 1) < 0.02
assert abs(log_rule(137)[0] - 0.5) < 1e-12 and abs(log_rule(137)[1] / 1.24e-8 - 1) < 0.01
assert abs(mid_rule(4000) / mid_rule(1000) - 0.5) < 0.02 and MID[-1] > 0.1

ALT = ("Left: a curve over u from minus 8 to 3 that rises slowly from 0, has its top of about 0.43 near u = minus 0.7 and "
       "falls fast to 0 before u = 2. Dots lie on it at a distance of one half. Right: the logarithm of the error against the "
       "number of nodes up to 137. The dots go down from about 0 to about minus 8. The squares go down slowly from slightly above 0 to about minus 0.4.")


@figure("n23-melh-grid", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def grid(left, right):
    left.axes(-8, 3.1, 0, 0.5, xlabel="u", ylabel="F", xticks=[-8, -6, -4, -2, 0, 2], yticks=[0.2, 0.4], over=0.03,
              zero="", origin=(-8, 0))
    left.function(F, -8, 3, n=300, color="series1", width=1.2)
    for k in range(23):
        u = -8 + 0.5 * k
        left.segment((u, 0), (u, F(u)), color="muted", width=0.4)
        left.point((u, F(u)), color="series1", r=1.4)
    right.axes(0, 145, -9, 1, xlabel="", ylabel=r"\log_{10}", xticks=[50, 100], yticks=[-8, -6, -4, -2, 0], over=0.3,
               zero="", origin=(0, -9))
    a = [(n, math.log10(e)) for n, e in zip(NS, LOG)]
    b = [(n, math.log10(e)) for n, e in zip(NS, MID)]
    right.polyline(a, color="series1", width=0.7)
    right.polyline(b, color="series2", width=0.7)
    right.points(a, color="series1", r=1.7)
    for x, y in b:
        right.path([(x - 1.6, y - 0.16), (x + 1.6, y - 0.16), (x + 1.6, y + 0.16), (x - 1.6, y + 0.16)], closed=True,
                   color="series2", fill="series2", width=0.4)
