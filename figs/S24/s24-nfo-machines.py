"""S24, Chapter 2, fig:nfo-machines (03-nfo-compositions.md).

Left: the chain of three machines for e^(-x^2): square, change the sign, e to the power. The input 1.5 gives 2.25,
then -2.25, then e^(-2.25) = 0.105. Right: the bell curve y = e^(-x^2) with the point (1.5, 0.105).
"""
import math

from mhb.figlib import WIDE, figure

steps = [1.5, 1.5 ** 2, -(1.5 ** 2), math.exp(-(1.5 ** 2))]
assert steps[1] == 2.25 and steps[2] == -2.25 and abs(steps[3] - 0.105) < 0.001

ALT = ("Left: three boxes in a column joined by arrows. The number 1.5 enters the first box, square, and 2.25 "
       "comes out. It enters the second box, change the sign, and minus 2.25 comes out. It enters the third box, e "
       "to the power, and 0.105 comes out. Right: the bell-shaped graph of y = e to the minus x squared, with its "
       "top at (0, 1), falling toward the axis on both sides, with the point (1.5, 0.105) marked.")


@figure("s24-nfo-machines", size=(WIDE, 2.7), panels=2, ratios=(1, 1.3), share=False, aspect="auto", alt=ALT)
def machines(a, b):
    a.view(-1.6, 3.6, -0.3, 6.8)
    names = [r"\text{square}", r"\text{change the sign}", r"e^{\,u}"]
    vals = ["1.5", "2.25", "-2.25", "0.105"]
    ys = [5.0, 3.2, 1.4]
    a.label((1.0, 6.45), "x = " + vals[0], pos="center", size="footnotesize")
    for i, y in enumerate(ys):
        a.polygon([(-0.2, y - 0.45), (2.2, y - 0.45), (2.2, y + 0.45), (-0.2, y + 0.45)], fill="accent!12",
                  color="accent")
        a.label((1.0, y), names[i], pos="center", size="footnotesize")
        a.arrow((1.0, y + 1.15 if i == 0 else y + 1.35), (1.0, y + 0.5))
        if i > 0:
            a.label((1.15, y + 0.9), vals[i], pos="right", size="footnotesize")
    a.arrow((1.0, ys[-1] - 0.5), (1.0, 0.25))
    a.label((1.0, 0.0), r"e^{-x^2} \approx " + vals[3], pos="center", size="footnotesize")
    b.axes(-3, 3, 0, 1.15, xticks=[-2, -1, 1, 1.5, 2], xticklabels=["-2", "-1", "1", "", "2"], yticks=[0.5, 1],
           yticklabels=["0.5", ""])
    b.label((0, 1), "1", pos="above left", size="footnotesize")   # off the curve at its peak
    b.function(lambda x: math.exp(-x * x), -3, 3, n=300)
    b.helper((1.5, 0), (1.5, steps[3]))
    b.point((1.5, steps[3]), "(1.5,\\ 0.105)", pos="above right", color="accent", size="footnotesize")
    b.label((0, 1), r"y = e^{-x^2}", pos="above right", size="footnotesize")
