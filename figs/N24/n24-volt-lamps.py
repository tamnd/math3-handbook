"""N24, Chapter 1, fig:volt-lamps. The density f of the life of a lamp and the rate h of replacements.

f(t) = t e^{-t} has the mean 2, and h(t) = (1 - e^{-2t})/2 solves h = f + f * h. The program checks the equation with
Simpson's rule at three times, and the values .4323, .4908 and .4988 of the table.
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return t * math.exp(-t)


def h(t):
    return (1 - math.exp(-2 * t)) / 2


def simpson(g, b, n=400):
    d = b / n
    return d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(i * d) for i in range(n + 1))


for _t, _v in ((1, 0.4323), (2, 0.4908), (3, 0.4988)):
    assert abs(h(_t) - f(_t) - simpson(lambda s: f(_t - s) * h(s), _t)) < 1e-9
    assert abs(h(_t) - _v) < 5e-5

ALT = ("Two curves for times from 0 to 6. The curve f rises from 0 to its largest value 0.37 at the time 1 and then "
       "falls towards 0. The curve h starts at 0 with the same slope, stays above f, and flattens out close below a "
       "dashed horizontal line at the height 1/2. Dots mark h at the times 1, 2 and 3.")


@figure("n24-volt-lamps", size=(FULL * 0.72, 2.2), aspect="auto", alt=ALT)
def lamps(c):
    c.axes(0, 6.2, 0, 0.6, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.25, 0.5],
           yticklabels=["0.25", r"\frac12"], over=0.04)
    c.segment((0, 0.5), (6.1, 0.5), color="muted", width=0.9, dash="dashed")
    c.function(f, 0, 6, n=300, color="series1", width=1.2)
    c.function(h, 0, 6, n=300, color="series2", width=1.4)
    c.points([(t, h(t)) for t in (1, 2, 3)], color="series2", r=1.8)
    c.label((4.4, f(4.4)), "f", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((4.4, h(4.4)), "h", pos="below", size="footnotesize", color="series2", gap=4)
