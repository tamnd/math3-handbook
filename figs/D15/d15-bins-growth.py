"""D15, Chapter 2, fig:bins-growth. The functions ln n/ln ln n and ln ln n/ln 2 against log10 n, for n from 18 to
10^12: the order of the maximum load with one choice and with two choices.

The program checks the values 3.574, 5.261 and 6.837 of ln n/ln ln n and 2.788, 3.788 and 4.373 of ln ln n/ln 2 at
n = 10^3, 10^6 and 10^9, that both functions increase on the range, and that the first one is above the second on
the whole range, with a gap that grows.
"""

import math

from mhb.figlib import figure, style


def one(x):
    ln = x * math.log(10)
    return ln / math.log(ln)


def two(x):
    return math.log(x * math.log(10)) / math.log(2)


for x, a, b in [(3, 3.574, 2.788), (6, 5.261, 3.788), (9, 6.837, 4.373)]:
    assert math.isclose(one(x), a, abs_tol=5e-4) and math.isclose(two(x), b, abs_tol=5e-4)
XS = [1.25 + 10.75 * i / 215 for i in range(216)]
assert all(one(XS[i + 1]) > one(XS[i]) and two(XS[i + 1]) > two(XS[i]) for i in range(215))
assert all(one(x) > two(x) for x in XS)
assert all(one(XS[i + 1]) - two(XS[i + 1]) > one(XS[i]) - two(XS[i]) for i in range(30, 215))

ALT = ("A plot against log10 n from 1.25 to 12 of two increasing curves. The solid upper curve, ln n over ln ln n, "
       "rises from about 2.7 to about 8.3. The dashed lower curve, ln ln n over ln 2, rises from about 1.5 to about "
       "4.8 and flattens. Dots mark both curves at log10 n equal to 3, 6 and 9, with their values.")


@figure("d15-bins-growth", size=(4.2, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 12, 0, 9, xlabel=r"\log_{10} n", ylabel="", xticks=[3, 6, 9, 12], yticks=[2, 4, 6, 8], over=0.5)
    c.curve([(x, one(x)) for x in XS], color="series1", width=style.CURVE)
    c.curve([(x, two(x)) for x in XS], color="series2", width=style.CURVE, dash="dashed")
    for x in (3, 6, 9):
        c.point((x, one(x)), r=1.6, color="series1")
        c.label((x, one(x)), f"{one(x):.3f}", pos="above left", size="footnotesize", gap=2)
        c.point((x, two(x)), r=1.6, color="series2")
        c.label((x, two(x)), f"{two(x):.3f}", pos="below right", size="footnotesize", gap=2)
    c.label((12, one(12)), r"\tfrac{\ln n}{\ln \ln n}", pos="right", size="footnotesize", gap=3)
    c.label((12, two(12)), r"\tfrac{\ln \ln n}{\ln 2}", pos="right", size="footnotesize", gap=3)
