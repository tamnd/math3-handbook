"""S15, Chapter 10, fig:mm-cinema (04-mm-best-price.md).

The revenue R(n) = 100(10 + n)(15 - n) of the cinema after n steps of 5 coins. The parabola is dashed; only the whole
numbers n = 0, ..., 8 (dots) are allowed. The axis n = 2.5 lies between n = 2 and n = 3, which have the same revenue.
"""
from mhb.figlib import WIDE, figure

R = lambda n: 100 * (10 + n) * (15 - n)
assert R(2) == R(3) == 15600 and R(0) == 15000


@figure("s15-mm-cinema", size=(WIDE, 2.4), aspect="auto", alt="A dashed downward arch with dots at the whole numbers 0 to 8. The two dots at 2 and 3 are at the same greatest height, 15600, on the two sides of a dotted vertical line at 2.5.")
def cinema(c):
    c.axes(-0.5, 8.8, 12000, 15900, xlabel="n", ylabel="R", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[13000, 14000, 15000], grid=True, origin=(0, 12000), zero="")
    c.function(R, 0, 8.4, color="muted", dash="dashed")
    c.segment((2.5, 12000), (2.5, 15625), color="muted", dash="dotted")
    for n in range(9):
        c.point((n, R(n)), color="accent" if n in (2, 3) else "ink")
    c.label((2.5, 15625), "n = 2.5", pos="above", size="footnotesize", color="muted")
