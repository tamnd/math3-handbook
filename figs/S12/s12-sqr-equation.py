"""S12, Chapter 7, fig:sqr-equation. The graph of y = x^2 for x from -3 to 3 and a horizontal line y = c, in three
cases: (a) c = 4, two crossings at x = -2 and x = 2; (b) c = 0, one point at x = 0; (c) c = -1, no crossing.

Method: the crossings are the solutions of x^2 = c, found by testing the numbers x = k/10 from -3 to 3 and kept when
x^2 = c exactly (in tenths). The code checks that there are 2, 1 and 0 of them.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure

CS = [4, 0, -1]
XS = [F(k, 10) for k in range(-30, 31)]
sols = {c: [x for x in XS if x * x == c] for c in CS}
assert [len(sols[c]) for c in CS] == [2, 1, 0]
assert sols[4] == [-2, 2] and sols[0] == [0]
YS = 0.5


@figure("s12-sqr-equation", size=(WIDE, 2.2), panels=3, share=True, alt="Three copies of the curve y equals x squared. In the first a line at the height 4 meets it at x equals minus 2 and x equals 2. In the second the line at the height 0 touches it at the origin only. In the third a line at the height minus 1 does not meet it.")
def equation(a, b, c3):
    for p, c in zip((a, b, c3), CS):
        p.axes(-3, 3, -1.5 * YS, 9 * YS, xticks=[-2, 2] if c >= 0 else [], yticks=[], zero="", ylabel="")
        p.function(lambda x: x * x * YS, -3, 3)
        # below the x axis the line stops short of the right end, clear of the x label
        p.segment((-3, c * YS), (3 if c >= 0 else 2.4, c * YS), color="accent", dash="dashed")
        for x in sols[c]:
            p.point((float(x), c * YS), color="accent")
    a.caption = "$c = 4$: two solutions"
    b.caption = "$c = 0$: one solution"
    c3.caption = "$c = -1$: no solution"
