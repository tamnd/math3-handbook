"""P4, Chapter 5, fig:ppp-coal. The number of British coal mining disasters up to each date, and the fitted mean.

The dates are in examples/P4/data/coal.csv. The two-level rate is fitted by maximum likelihood on [1851, 1963]: for
each date, the disaster at that date counts before the change or after it. The program checks the change on day
14313 after 31 December 1850, which is 10 March 1890, the counts 125 and 66, and the rates 3.190, 0.906 and 1.705.
"""

import datetime
import math

from _ppp import column, steps
from mhb.figlib import FULL, figure

X = [float(x) for x in column("coal.csv", "date")]
A, B = 1851.0, 1963.0
assert len(X) == 191 and X == sorted(X)


def level(n, s):
    return n * math.log(n / s) if n else 0.0


GAIN, C, K = max((level(k, c - A) + level(191 - k, B - c) - level(191, B - A), c, k)
                 for i, c in enumerate(X) for k in (i, i + 1))
R1, R2 = K / (C - A), (191 - K) / (B - C)
assert K == 125 and abs(GAIN - 36.56) < 0.005
assert datetime.date(1850, 12, 31) + datetime.timedelta(days=round((C - 1851) * 365.25)) == datetime.date(1890, 3, 10)
assert abs(R1 - 3.190) < 5e-4 and abs(R2 - 0.906) < 5e-4 and abs(191 / 112 - 1.705) < 5e-4

ALT = ("A staircase that counts the 191 disasters from 1851 to 1962. It rises steeply until about 1890 and then much "
       "more slowly. A line with a kink in 1890, with the slopes 3.190 and 0.906 a year, follows it closely. The "
       "dashed straight line of the constant rate 1.705 lies far below it.")


@figure("p4-ppp-coal", size=(FULL, 2.4), aspect="auto", alt=ALT)
def coal(c):
    c.axes(1849, 1965, 0, 205, xlabel="", ylabel="", xticks=[1851, 1870, 1890, 1910, 1930, 1950], yticks=[0, 50, 100,
           150], over=1.0, origin=(1849, 0), zero="")
    c.segment((A, 0), (B, 191), color="muted", width=0.7, dash="dashed")
    c.curve(steps(X, [1] * 191, B, x0=A), color="series1", width=0.9)
    c.curve([(A, 0), (C, K), (B, 191)], color="series2", width=0.9)
    c.segment((C, 0), (C, K), color="light", width=0.5)
    c.text((1868, 110), "disasters", size="footnotesize", color="series1")
    c.label((1925, 172), "m(t)", pos="above left", size="footnotesize", color="series2")
