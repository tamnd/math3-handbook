"""D15, Chapter 2, fig:bins-poisson. The law of the load of one bin when n balls go into n bins, which is Bin(n, 1/n),
for n = 5 and n = 50, against the Poisson law with mean 1, for the loads k = 0, ..., 5.

The program computes the three laws exactly with fractions (the Poisson law in floating point), checks that the
total variation distance to the Poisson law falls from n = 5 to n = 50, with the values 0.0626 and 0.0056 (to
4 places), and that the binomial law for n = 5 has more mass at load 1 and less at loads 0 and 3 than the Poisson
law, as the bars show.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style


def binom(n, k):
    return float(Fraction(math.comb(n, k) * (n - 1) ** (n - k), n ** n)) if k <= n else 0.0


def poisson(k):
    return math.exp(-1) / math.factorial(k)


def tv(n):
    s = sum(abs(binom(n, k) - poisson(k)) for k in range(n + 1))
    s += 1 - sum(poisson(k) for k in range(n + 1))
    return s / 2


assert math.isclose(tv(5), 0.0626, abs_tol=5e-5) and math.isclose(tv(50), 0.0056, abs_tol=5e-5)
assert binom(5, 1) > poisson(1) and binom(5, 0) < poisson(0) and binom(5, 3) < poisson(3)
K = 6

ALT = ("A bar chart of probabilities against the load k from 0 to 5. At each k there are two bars, for 5 balls in "
       "5 bins and for 50 balls in 50 bins, and a dot for the Poisson law with mean 1. The bars and dots lie between 0.32 and 0.41 "
       "at k equal to 0 and 1, near 0.19 at 2, near 0.06 at 3, and almost 0 at 4 and 5. The bar for 5 bins at "
       "k equal to 1 is visibly above its dot, and the bar for 50 bins almost touches its dot at every k.")


@figure("d15-bins-poisson", size=(4.4, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.6, K - 0.4, 0, 0.45, xlabel="k", ylabel="", xticks=list(range(K)), yticks=[0.1, 0.2, 0.3, 0.4],
           origin=(-0.6, 0), over=0.03, zero="")
    w = 0.3
    for k in range(K):
        for x0, v, col, t in [(k - w, binom(5, k), "series1", 0.5), (k, binom(50, k), "series2", 0.55)]:
            if v > 0:
                box = [(x0, 0), (x0 + w, 0), (x0 + w, v), (x0, v)]
                c.region(box, color=col, k=t)
                c.polygon(box, color="ink", width=style.CTRL)
        c.point((k, poisson(k)), r=1.8, color="ink")
    items = [("n = 5", "series1", 0.5), ("n = 50", "series2", 0.55)]
    for j, (name, col, t) in enumerate(items):
        y = 0.41 - 0.05 * j
        box = [(3.3, y - 0.015), (3.6, y - 0.015), (3.6, y + 0.015), (3.3, y + 0.015)]
        c.region(box, color=col, k=t)
        c.polygon(box, color="ink", width=style.CTRL)
        c.label((3.7, y), name, pos="right", size="footnotesize", gap=1)
    c.point((3.45, 0.31), r=1.8, color="ink")
    c.label((3.7, 0.31), r"\text{Poisson, mean } 1", pos="right", size="footnotesize", gap=1)
