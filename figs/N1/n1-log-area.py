"""N1, Chapter 16, fig:elem-log-area. The logarithm as an area under the hyperbola y = 1/t.

ln 2 is the area under y = 1/t from t = 1 to t = 2, and ln 3 the area from 1 to 3. The method: the program
computes both areas with the midpoint rule on 10^5 pieces and checks them against ln 2 = 0.693147 and
ln 3 = 1.098612 from the text, and checks ln 2 + ln(3/2) = ln 3, so the two shaded pieces add up.
"""

import math

from mhb.figlib import WIDE, figure, style


def area(a, b, n=100000):
    h = (b - a) / n
    return sum(h / (a + (k + 0.5) * h) for k in range(n))


A2, A3, A32 = area(1, 2), area(1, 3), area(2, 3)
assert abs(A2 - 0.6931471805599453) < 1e-9
assert abs(A3 - 1.0986122886681098) < 1e-9
assert abs(A2 + A32 - A3) < 1e-9 and abs(A32 - math.log(1.5)) < 1e-9

ALT = ("The hyperbola y = 1/t for t from 0.3 to 4.2. The region under it from t = 1 to t = 2 is shaded and "
       "marked ln 2; the region from t = 2 to t = 3 is shaded lighter and marked ln(3/2). Together they make ln 3.")


@figure("n1-log-area", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def log_area(c):
    c.axes(0, 4.2, 0, 2.8, xlabel="t", ylabel="y", xticks=[1, 2, 3, 4], yticks=[1, 2])
    pts = [(1 + k / 100, 1 / (1 + k / 100)) for k in range(101)]
    c.region([(1, 0)] + pts + [(2, 0)], color="accent", k=style.REGION_STRONG)
    pts = [(2 + k / 100, 1 / (2 + k / 100)) for k in range(101)]
    c.region([(2, 0)] + pts + [(3, 0)], color="accent", k=style.REGION)
    c.function(lambda t: 1 / t, 1 / 2.8, 4.2, color="ink")
    c.label((1.5, 0.3), r"\ln 2", size="footnotesize")
    c.label((2.5, 0.2), r"\ln \tfrac32", size="footnotesize")
    c.label((0.5, 2), r"y = 1/t", pos="right", size="footnotesize")
