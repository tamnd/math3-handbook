"""N1, Chapter 12, fig:tech-integral-test. The integral test as two rows of rectangles.

f(x) = x^(-1.5) on [1, 7]. (a) Rectangles of heights f(1), ..., f(6) over [k, k + 1] lie above the graph. (b)
Rectangles of heights f(2), ..., f(7) over [k - 1, k] lie below it. The program checks both inequalities with the
exact integral 2 - 2/sqrt(7).
"""

import math

from mhb.figlib import FULL, figure, style


def f(x):
    return x ** -1.5


I = 2 - 2 / math.sqrt(7)
upper = sum(f(k) for k in range(1, 7))
lower = sum(f(k) for k in range(2, 8))
assert lower < I < upper


def bars(c, left):
    for k in range(1, 7):
        h = f(k) if left else f(k + 1)
        c.region([(k, 0), (k + 1, 0), (k + 1, h), (k, h)], color="grey", k=0.8, edge="muted", width=style.CONSTR)


@figure("n1-integral-test", size=(FULL, 1.9), panels=2, aspect="auto", alt="Two copies of the decreasing curve y = x to the power -1.5 from 1 to 7. Left: rectangles over each unit interval with the height of the curve at the left end, which stick out above the curve. Right: rectangles with the height at the right end, which lie under the curve.")
def integral_test(p, q):
    for c, left in ((p, True), (q, False)):
        c.axes(0, 7.4, 0, 1.1, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[1])
        bars(c, left)
        c.function(f, 0.95, 7.3)
    q.label((2.3, f(2.3)), r"y = f(x)", pos="above right", size="footnotesize")
    p.caption = r"$\int_1^7 f \le f(1) + \dots + f(6)$"
    q.caption = r"$f(2) + \dots + f(7) \le \int_1^7 f$"
