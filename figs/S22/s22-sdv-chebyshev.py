"""S22, Chapter 3, fig:sdv-chebyshev.

The ozone readings of the 116 days of May to September 1973 in New York with a reading (Chambers et al. 1983), in
classes of 10 ppb on a density scale. The mean is 42.1 and the SD is 32.8 ppb. The mean minus two SDs, -23.6, lies
below 0, so only the line at the mean plus two SDs, 107.8, is drawn. 7 days (6.0%) lie at 107.8 or above.
"""
from math import sqrt

from mhb.figlib import FULL, figure

from s22_dst_draw import OZONE, bars, density

E = list(range(0, 180, 10))
H = density(OZONE, E)
N = len(OZONE)
M = sum(OZONE) / N
SD = sqrt(sum((x - M) ** 2 for x in OZONE) / N)
FAR = sum(1 for x in OZONE if abs(x - M) >= 2 * SD)
assert abs(M - 42.13) < 0.01 and abs(SD - 32.85) < 0.01 and M - 2 * SD < 0
assert FAR == 7 and round(100 * FAR / N, 1) == 6.0 and all(x > M for x in OZONE if abs(x - M) >= 2 * SD)
SH = [i for i in range(len(E) - 1) if E[i] >= 110]


@figure("s22-sdv-chebyshev", size=(FULL, 2.2), aspect="auto", alt="A histogram of 116 daily ozone readings from 0 to 170 parts per billion, skewed to the right. A dashed line marks the mean 42.1, and a second dashed line marks 107.8, two standard deviations above the mean. The bars beyond it are darker; they hold 7 days, 6 percent of the data.")
def cheb(c):
    c.axes(-2, 175, 0, 2.3, xlabel="", ylabel="", xticks=list(range(0, 171, 20)), yticks=[0.5, 1, 1.5, 2],
           yticklabels=["0.5", "1", "1.5", "2"], origin=(-2, 0), zero="")
    bars(c, E, H, shade=SH)
    for x, t in ((M, "mean 42.1"), (M + 2 * SD, "mean + 2 SD = 107.8")):
        c.segment((x, 0), (x, 2.05), color="ink", dash="dashed", width=0.9)
        c.text((x, 2.05), t, pos="above right", size="footnotesize")
    c.text((140, 0.45), r"7 days, 6.0\%", pos="above", size="footnotesize")
    c.text((-2, 2.35), r"\% per ppb", pos="above right", size="footnotesize")
    c.text((175.5, 0.1), "ppb", pos="above left", size="footnotesize")
