"""S22, Chapter 7, fig:lsl-two-lines (05-lsl-predict.md).

The test scores of fig:lsl-regression with two least-squares lines through the point of the means: the line for
predicting the second test from the first (slope 0.61) and the line for predicting the first test from the second
(in the plot, slope 1/0.596 = 1.68).
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import lsq
from s22_lsl_draw import TEST1, TEST2, mean_sd

MX, _ = mean_sd(TEST1)
MY, _ = mean_sd(TEST2)
B, A = lsq(TEST1, TEST2)
BX, AX = lsq(TEST2, TEST1)
assert abs(B - 0.614) < 5e-4 and abs(BX - 0.5955) < 5e-4 and abs(1 / BX - 1.679) < 5e-4


@figure("s22-lsl-two-lines", size=(FULL * 0.6, 2.4), aspect="auto", alt="The 40 pupils of the two tests with two lines that cross at the point of the means. The solid line, for predicting the second test, is less steep than 45 degrees. The dashed line, for predicting the first test, is steeper than 45 degrees.")
def two_lines(c):
    c.axes(35, 85, 35, 85, xlabel="", ylabel="", xticks=[40, 50, 60, 70, 80], yticks=[40, 50, 60, 70, 80],
           origin=(35, 35), zero="")
    c.function(lambda x: A + B * x, 38, 84, color="accent")
    y0, y1 = 38, 84
    c.segment((AX + BX * y0, y0), (AX + BX * y1, y1), color="ink", dash="dashed")
    for x, y in zip(TEST1, TEST2):
        c.point((x, y), r=1.4, color="muted")
    c.point((MX, MY), r=2.2)
    c.text((35, 87), "second test", pos="right", size="footnotesize")
    c.text((84.5, 37.5), "first test", pos="left", size="footnotesize")
