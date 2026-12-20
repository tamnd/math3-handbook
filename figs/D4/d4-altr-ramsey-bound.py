"""D4, Chapter 2, fig:altr-ramsey-bound. The deletion bound for the diagonal Ramsey number R(10, 10).

The curve is f(n) = n - C(n, 10) 2^(-44), the size of the colored complete graph that the deletion method leaves for
k = 10. The method: the program computes f exactly with fractions for 10 <= n <= 165, checks that its maximum is at
n = 127 with value about 115.1, and that n = 100 is the largest n with C(n, 10) 2^(-44) < 1, the limit of the first
moment bound.
"""

from fractions import Fraction as F
from math import comb

from mhb.figlib import WIDE, figure, style

K = 10


def bad(n):
    return F(comb(n, K), 2 ** (comb(K, 2) - 1))


def f(n):
    return n - bad(n)


NS = list(range(K, 166))
BEST = max(NS, key=f)
assert BEST == 127 and abs(float(f(BEST)) - 115.1) < 0.05
FIRST = max(n for n in NS if bad(n) < 1)
assert FIRST == 100
assert f(164) < 0 < f(163)
ROOT = 163 + float(f(163) / (f(163) - f(164)))   # where the curve meets the axis

ALT = ("A plot of the bound n minus C(n, 10) times 2 to the power -44 against n from 10 to 164. It rises with slope "
       "near 1, bends, reaches its top 115.1 at n = 127, and falls fast to 0 near n = 164. A dashed "
       "vertical line marks n = 100.")


@figure("d4-altr-ramsey-bound", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def ramsey_bound(c):
    c.axes(0, 170, 0, 130, xlabel="n", ylabel="", xticks=[50, 100, 127, 150], yticks=[50, 100, 115.1],
           yticklabels=["50", "100", "115.1"])
    c.helper((FIRST, 0), (FIRST, float(f(FIRST))))
    c.curve([(n, float(f(n))) for n in NS if f(n) >= 0] + [(ROOT, 0)])
    c.point((BEST, float(f(BEST))), color="accent", r=2.0)
    c.helper((0, float(f(BEST))), (BEST, float(f(BEST))))
