"""P3, Chapter 5, fig:wconv-mapping. The law of the square of a standardized binomial count against chi-squared.

For S binomial with p = 0.3 and n = 10 and 100, let X = (S - np) / sqrt(np(1-p)). The step curve is the
distribution function of X^2, and the dashed curve is the distribution function erf(sqrt(x/2)) of the
chi-squared law with one degree of freedom. The program checks that the largest gap between the two at the jumps
falls from n = 10 to n = 100.
"""

import math

from mhb.figlib import FULL, figure

P = 0.3
NS = (10, 100)
XM = 6.0


def square_law(n):
    mu, sd = n * P, math.sqrt(n * P * (1 - P))
    mass = {}
    for k in range(n + 1):
        lg = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        y = round(((k - mu) / sd) ** 2, 12)
        mass[y] = mass.get(y, 0.0) + math.exp(lg + k * math.log(P) + (n - k) * math.log(1 - P))
    return sorted(mass.items())


def chi2(x):
    return math.erf(math.sqrt(max(x, 0) / 2))


def gap(atoms):
    c, d = 0.0, 0.0
    for y, q in atoms:
        d = max(d, abs(chi2(y) - c))
        c += q
        d = max(d, abs(chi2(y) - c))
    return d


GAPS = [gap(square_law(n)) for n in NS]
assert GAPS[1] < GAPS[0]

ALT = ("Two panels over 0 to 6, each with a rising step curve and a dashed smooth curve that rises from 0 toward 1. "
       "For n = 10 the steps are few and large and stray from the smooth curve. For n = 100 the steps are small "
       "and follow it closely.")


@figure("p3-wconv-mapping", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def mapping(*cs):
    for cv, n, g in zip(cs, NS, GAPS):
        cv.axes(0, XM, 0, 1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], origin=(0, 0),
                over=0.5)
        pts, c, prev = [(0.0, 0.0)], 0.0, 0.0
        for y, q in square_law(n):
            if y > XM:
                break
            pts += [(y, c)]
            c += q
            pts += [(y, c)]
        pts.append((XM, c))
        cv.path(pts, color="accent", width=0.7)
        cv.function(chi2, 0, XM, n=300, color="ink", width=0.7, dash="dashed")
        cv.caption = rf"$n = {n}$, largest gap ${g:.3f}$"
