"""N23, Chapter 3, fig:smby-orders. The means of order k = 0, 1, 2, 3 of 1 - 2 + 3 - 4 + ...

S^0 = s, S^k_n = S^(k-1)_0 + ... + S^(k-1)_n, and sigma^k_n = S^k_n / C(n + k, k). The program works with fractions. It
checks that the means of order 1 are 0 for odd n and (n + 2)/(2n + 2) for even n, and that the means of the orders 2 and
3 are within 1/n of 1/4 for n >= 4.
"""

import math
from fractions import Fraction
from itertools import accumulate

from mhb.figlib import FULL, figure

N = 30


def means(k):
    row = list(accumulate((-1) ** n * (n + 1) for n in range(N + 1)))
    for _ in range(k):
        row = list(accumulate(row))
    return [Fraction(v, math.comb(n + k, k)) for n, v in enumerate(row)]


QUARTER = Fraction(1, 4)
assert means(0)[:6] == [1, -1, 2, -2, 3, -3]
assert all(m == (0 if n % 2 else Fraction(n + 2, 2 * n + 2)) for n, m in enumerate(means(1)))
assert all(abs(m - QUARTER) <= Fraction(1, n) for k in (2, 3) for n, m in enumerate(means(k)) if n >= 4)

ALT = ("Four pictures over n from 0 to 30 with a dashed line at the height 1/4. In the first one six dots jump with growing "
       "steps between 3 and -3. In the second one the dots lie on two branches, one at 0 and one that falls to 1/2. In "
       "the third and the fourth one the dots come close to the dashed line, from both sides.")


@figure("n23-smby-orders", size=(FULL, 1.75), aspect="auto", alt=ALT, panels=4, share=False)
def orders(*panels):
    for k, c in enumerate(panels):
        lo, hi, ticks, names = ((-3.4, 3.4, [-3, 0, 3], None) if k == 0 else
                                (-0.2, 1.08, [0, 0.25, 0.5, 1], ["0", r"\tfrac14", r"\tfrac12", "1"]))
        c.axes(-1.5, 31, lo, hi, xlabel="", ylabel="", xticks=[0, 10, 20, 30], yticks=ticks, yticklabels=names,
               over=0.02 * (hi - lo), zero="", origin=(-1.5, lo))
        c.segment((-1.5, 0.25), (31, 0.25), color="muted", width=0.8, dash="dashed")
        pts = [(n, float(m)) for n, m in enumerate(means(k)) if abs(m) <= 3]
        assert len(pts) == (6 if k == 0 else N + 1)
        c.points(pts, color="accent", r=1.1)
        c.text((17, hi), f"({'abcd'[k]})", pos="center", size="footnotesize")
