"""N1, Chapter 10, fig:ri-riemann-criterion. The gap between the upper and the lower sum shrinks as the partition gets finer.

The function x^2 on [0, 1] with the partitions into n = 4, 8 and 16 equal pieces. The dark rectangles make the lower
sum L_n, and the light strips between the lower and the upper rectangles make the gap U_n - L_n. Since x^2 increases,
the strip over [x_{k-1}, x_k] has the height x_k^2 - x_{k-1}^2, and the strips stack into one column of width 1/n and
height 1. So U_n - L_n = 1/n. The program checks this with fractions for the three values of n.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

NS = [4, 8, 16]
for n in NS:
    lo = sum(Fr(k - 1, n) ** 2 * Fr(1, n) for k in range(1, n + 1))
    hi = sum(Fr(k, n) ** 2 * Fr(1, n) for k in range(1, n + 1))
    assert hi - lo == Fr(1, n) and lo == Fr((n - 1) * n * (2 * n - 1), 6 * n ** 3)


def panel(c, n):
    c.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    for k in range(1, n + 1):
        x0, x1 = (k - 1) / n, k / n
        c.region([(x0, 0), (x1, 0), (x1, x0 * x0), (x0, x0 * x0)], k=0.6, edge="ink", width=style.CONSTR * 0.6)
        c.region([(x0, x0 * x0), (x1, x0 * x0), (x1, x1 * x1), (x0, x1 * x1)], color="grey", k=0.55, edge="ink", width=style.CONSTR * 0.6)
    c.function(lambda x: x * x, 0, 1.02)


@figure("n1-riemann-criterion", size=(FULL, 1.9), panels=3, aspect="auto", alt="Three copies of the parabola y = x squared on the unit interval, with 4, 8 and 16 strips. Dark rectangles under the curve and thin light strips along the curve; the light strips get thinner as the number of strips grows.")
def riemann_criterion(a, b, c):
    for cv, n in zip((a, b, c), NS):
        panel(cv, n)
        cv.caption = rf"$n = {n}$, $U - L = \tfrac{{1}}{{{n}}}$"
