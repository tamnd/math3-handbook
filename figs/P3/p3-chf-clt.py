"""P3, Chapter 6, fig:chf-clt. The characteristic functions of standardized sums of uniform steps.

The step is uniform on [-sqrt 3, sqrt 3], with the mean 0, the variance 1 and the characteristic function
sin(sqrt(3) t) / (sqrt(3) t). The standardized sum of n steps has the characteristic function phi(t / sqrt n)^n.
The panel draws it on [0, 4] for n = 1, 2, 5 and 20, against exp(-t^2 / 2) (dashed). The program checks the values
at t = 1 and t = 2 against those of the Go example.
"""

import math

from mhb.figlib import FULL, figure


def phin(n, t):
    s = math.sqrt(3) * t / math.sqrt(n)
    return (math.sin(s) / s if s else 1.0) ** n


NS = (1, 2, 5, 20)
assert [round(phin(n, 1), 5) for n in NS] == [0.56986, 0.58997, 0.60026, 0.605]
assert [round(phin(n, 2), 5) for n in NS] == [-0.09149, 0.06787, 0.11193, 0.12982]

ALT = ("One panel over t from 0 to 4. A dashed bell exp(-t^2/2) falls from 1 to almost 0. Four solid curves start "
       "at 1: the curve for n = 1 dips below 0 near t = 2 and oscillates, and the curves for n = 2, 5 and 20 come "
       "closer to the bell in turn.")


@figure("p3-chf-clt", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def clt(c):
    c.axes(0, 4, -0.4, 1.05, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0, 0.5, 1], origin=(0, -0.4),
           over=0.2)
    c.path([(0, 0), (4, 0)], color="light", width=0.4)
    c.function(lambda t: math.exp(-t * t / 2), 0, 4, n=401, color="ink", width=0.7, dash="dashed")
    for n, col in zip(NS, ("series1", "series2", "series3", "series4")):
        c.function(lambda t, n=n: phin(n, t), 0, 4, n=401, color=col, width=0.8)
    c.label((2.6, -0.22), r"n = 1", pos="below", size="footnotesize", color="series1")
    c.label((3.55, 0.07), r"n = 2", pos="above", size="footnotesize", color="series2")
    c.label((2.15, 0.3), r"e^{-t^2/2}", pos="right", size="footnotesize")
