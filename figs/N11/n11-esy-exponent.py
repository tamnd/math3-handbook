"""N11, Chapter 12, fig:esy-exponent. The exponent gamma of De Giorgi's example for n = 2, ..., 8.

gamma = (n/2)(1 - 1/sqrt((2n - 2)^2 + 1)). The program checks gamma < 1 for n = 2, 1 < gamma < n/2 for n >= 3 and the
three values of the table in the text.
"""

import math

from mhb.figlib import FULL, figure


def gamma(n):
    return n / 2 * (1 - 1 / math.sqrt((2 * n - 2) ** 2 + 1))


assert gamma(2) < 1 and all(1 < gamma(n) < n / 2 for n in range(3, 9))
assert [round(gamma(n), 4) for n in (3, 4, 5)] == [1.1362, 1.6712, 2.1899]

ALT = ("Seven points for n = 2 to 8, close to a straight line. A dashed line n/2 lies above all points. A dashed "
       "horizontal line at height 1 lies above the first point and below the others.")


@figure("n11-esy-exponent", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1.4, 8.3, 0, 4.2, xlabel="n", ylabel=r"\gamma", origin=(1.4, 0), xticks=range(2, 9), yticks=[1, 2, 3, 4],
           over=0.1)
    c.segment((1.4, 0.7), (8.3, 4.15), color="ink", width=1.0, dash="dashed")
    c.segment((1.4, 1), (8.3, 1), color="ink", width=1.0, dash="dashed")
    for n in range(2, 9):
        c.point((n, gamma(n)), color="accent", r=2.4)
    c.label((6, 3), r"\frac n2", pos="above left")
    c.label((7.3, 1), r"|u| \text{ bounded for } \gamma \le 1", pos="below", size="footnotesize")
