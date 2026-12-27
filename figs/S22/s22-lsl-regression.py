"""S22, Chapter 7, fig:lsl-regression (03-lsl-regression.md).

Invented scores of 40 pupils in two tests: means 59.7 and 60.0, standard deviations 9.8 and 9.9, r = 0.60. The
dashed line goes through the point of the means with the slope sigma_y / sigma_x; the solid line is the
least-squares line, with the slope r sigma_y / sigma_x = 0.61. The open dots are the means of the 8 pupils with 70 or
more and of the 6 pupils with 50 or less in the first test.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import lsq
from s22_lsl_draw import TEST1, TEST2, corr, group_means, mean_sd

MX, SX = mean_sd(TEST1)
MY, SYD = mean_sd(TEST2)
R = corr(TEST1, TEST2)
B, A = lsq(TEST1, TEST2)
HI = group_means(TEST1, TEST2, lambda x: x >= 70)
LO = group_means(TEST1, TEST2, lambda x: x <= 50)
assert abs(R - 0.605) < 5e-4 and abs(B - 0.614) < 5e-4
assert HI[2] == 8 and abs(HI[0] - 73.75) < 1e-9 and abs(HI[1] - 70.25) < 1e-9
assert LO[2] == 6 and abs(LO[0] - 45.5) < 1e-9 and abs(LO[1] - 50.17) < 5e-3


@figure("s22-lsl-regression", size=(FULL * 0.6, 2.4), aspect="auto", alt="A scatter plot of 40 pupils, first test across and second test up, both from about 40 to 80. A dashed line rises at 45 degrees through the middle of the cloud and a solid line rises less steeply. Two open dots, one at the right and one at the left, lie close to the solid line, nearer to the middle height than the dashed line.")
def regression(c):
    c.axes(35, 85, 35, 85, xlabel="", ylabel="", xticks=[40, 50, 60, 70, 80], yticks=[40, 50, 60, 70, 80],
           origin=(35, 35), zero="")
    sd = SYD / SX
    c.segment((38, MY + sd * (38 - MX)), (82, MY + sd * (82 - MX)), color="muted", dash="dashed")
    c.function(lambda x: A + B * x, 38, 84, color="accent")
    for x, y in zip(TEST1, TEST2):
        c.point((x, y), r=1.4)
    for gx, gy, _ in (HI, LO):
        c.point((gx, gy), color="accent", hollow=True, r=2.8)
    c.text((35, 87), "second test", pos="right", size="footnotesize")
    c.text((84.5, 37.5), "first test", pos="left", size="footnotesize")
