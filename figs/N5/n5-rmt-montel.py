"""N5, Chapter 10, fig:rmt-montel.

The family f_n(z) = z^n on the real segment [0, 1.25] for n = 1, 3, 8, 20, 50, cut off at height 1.25. On [0, r]
with r < 1 all the functions are at most r <= 1, and they converge to 0 uniformly there. Past 1 they grow without
bound. So the family is locally bounded and normal on the unit disc, and no subsequence converges on a disc about 1.

The method: the program samples x^n, checks that x^n <= 0.9^n on [0, 0.9] and the growth at x = 1.2.
"""

from mhb.figlib import FULL, figure

NS = [1, 3, 8, 20, 50]
XS = [1.25 * k / 1000 for k in range(1001)]
assert all(x ** n <= 0.9 ** n for n in NS for x in XS if x <= 0.9)
assert 1.2 ** 50 > 9000
YMAX = 1.25
ALT = ("One panel. Graphs of x to the power n for five values of n on the interval from 0 to 1.25, cut off at "
       "height 1.25. All graphs pass through the point (1, 1). Left of 1 the graphs with large n hug the axis; right "
       "of 1 they rise steeply out of the picture.")


@figure("n5-rmt-montel", size=(FULL * 0.5, 2.3), alt=ALT)
def montel(c):
    c.view(-0.12, 1.42, -0.15, 1.4)
    c.axes(0, 1.35, 0, 1.33, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[1])
    c.line((1, 0), (1, 1.3), color="muted", dash="dashed")
    for k, n in enumerate(NS):
        pts = [(x, x ** n) for x in XS if x ** n <= YMAX]
        c.curve(pts, color=f"series{k + 1}", width=0.8)
    c.label((0.6, 0.6), "n = 1", pos="above left", size="scriptsize")
    c.label((1.03, 0.25), "n = 50", pos="right", size="scriptsize")
