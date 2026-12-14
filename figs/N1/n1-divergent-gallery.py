"""N1, Chapter 2, fig:seq-divergent-gallery. Three ways to diverge.

(a) (-1)^n oscillates between -1 and 1: bounded, but with no limit. (b) The sequence equal to n for even n and to 0
for odd n is unbounded, but it does not tend to infinity, since it comes back to 0 again and again. (c) sqrt(n)
tends to infinity: it passes each height M for good, from n > M^2 on. The method: the program checks the three
claims on the first 400 terms.
"""

import math

from mhb.figlib import FULL, figure, style

NMAX = 20
assert {(-1) ** n for n in range(1, 400)} == {-1, 1}
assert all((n if n % 2 == 0 else 0) == 0 for n in range(1, 400, 2))
assert all(math.sqrt(n) > 3 for n in range(10, 400)) and math.sqrt(9) == 3

ALT = ("Three plots over n = 1 to 20. In the first, points jump between 1 and -1. In the second, the even-numbered "
       "points climb along a line while the odd-numbered points stay on the axis. In the third, the points rise "
       "along the curve of the square root, ever more slowly but without end.")


@figure("n1-divergent-gallery", size=(FULL, 1.9), panels=3, aspect="auto", share=False, alt=ALT)
def gallery(a, b, c):
    a.axes(0, NMAX + 0.5, -1.3, 1.3, xlabel="n", ylabel="", xticks=[5, 10, 15], yticks=[-1, 1])
    b.axes(0, NMAX + 0.5, 0, 21, xlabel="n", ylabel="", xticks=[10, 20], yticks=[10, 20])
    c.axes(0, NMAX + 0.5, 0, 5, xlabel="n", ylabel="", xticks=[10, 20], yticks=[1, 2, 3, 4])
    for n in range(1, NMAX + 1):
        a.point((n, (-1) ** n), r=1.3, color="accent")
        b.point((n, n if n % 2 == 0 else 0), r=1.3, color="accent")
        c.point((n, math.sqrt(n)), r=1.3, color="accent")
    c.function(math.sqrt, 0, NMAX + 0.5, color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 3), (NMAX + 0.5, 3), color="ink", width=style.CTRL, dash="dotted")
    c.label((NMAX + 0.5, 3), "M", pos="right", size="footnotesize", gap=2)
    a.caption = "$(-1)^n$: oscillates"
    b.caption = "unbounded"
    c.caption = r"$\sqrt{n} \to \infty$"
