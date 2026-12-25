"""N1, Chapter 12, fig:tech-improper-tail. A convergent and a divergent tail.

The graphs of 1/x^2 and 1/x on [1, 8]. The region under 1/x^2 from 1 to b = 6 is shaded, with the area 1 - 1/6, and
the region under 1/x from 1 to b is shaded lighter, with the area ln 6. The program checks the two areas with a
midpoint sum.
"""

import math

from mhb.figlib import FULL, figure, style

B = 6.0


def mid(f, a, b, n=4000):
    w = (b - a) / n
    return sum(f(a + (k + 0.5) * w) for k in range(n)) * w


assert abs(mid(lambda x: 1 / x**2, 1, B) - (1 - 1 / B)) < 1e-5 and abs(1 - 1 / B - 0.833) < 1e-3
assert abs(mid(lambda x: 1 / x, 1, B) - math.log(B)) < 1e-5 and abs(math.log(B) - 1.792) < 1e-3


@figure("n1-improper-tail", size=(FULL, 2.0), aspect="auto", alt="The curves y = 1 over x squared and y = 1 over x from 1 to 8. The region under 1 over x squared from 1 to b = 6 is shaded dark, and the larger region under 1 over x is shaded lighter; the first area stays below 1, the second grows like ln b.")
def improper_tail(c):
    c.axes(0, 8.4, 0, 1.15, xlabel="x", ylabel="y", xticks=[1, 2, 4, B, 8], xticklabels=[r"$1$", r"$2$", r"$4$", r"$b$", r"$8$"], yticks=[0.5, 1])
    xs = [1 + (B - 1) * i / 120 for i in range(121)]
    c.region([(1, 0)] + [(x, 1 / x) for x in xs] + [(B, 0)], color="grey", k=0.85)
    c.region([(1, 0)] + [(x, 1 / x**2) for x in xs] + [(B, 0)], k=0.7)
    c.function(lambda x: 1 / x, 0.9, 8.2, color="muted")
    c.function(lambda x: 1 / x**2, 0.93, 8.2)
    c.segment((B, 0), (B, 1 / B), color="ink", width=style.CONSTR)
    c.label((7.4, 1 / 7.4), r"y = 1/x", pos="above", color="muted", size="footnotesize")
    c.label((3.15, 0.2), r"y = 1/x^2", pos="center", color="accent", size="scriptsize")
    c.label((1.6, 0.12), r"1 - \tfrac1b", pos="center", size="footnotesize")
