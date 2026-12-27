"""S22, Chapter 2, fig:dst-skew.

The ozone readings of 116 days in New York in 1973 (the data set airquality of R, Chambers et al. 1983) in classes
of 10 ppb from 0 to 170, on a density scale in percent per ppb. The distribution is skewed to the right. The median
31.5 and the mean 42.1 are marked; the long right tail pulls the mean above the median.
"""
from mhb.figlib import FULL, figure

from s22_dst_draw import OZONE, bars, density

E = list(range(0, 180, 10))
H = density(OZONE, E)
S = sorted(OZONE)
MED = (S[57] + S[58]) / 2
MEAN = sum(OZONE) / len(OZONE)
assert MED == 31.5 and round(MEAN, 1) == 42.1


@figure("s22-dst-skew", size=(FULL, 2.2), aspect="auto", alt="A histogram of 116 ozone readings from 0 to 170 ppb. The tallest bars are between 0 and 50, and a long thin tail runs out to the right up to 170. Dashed lines mark the median at 31.5 and the mean at 42.1, to the right of the median.")
def skew(c):
    c.axes(0, 175, 0, 2.6, xlabel="", ylabel="", xticks=list(range(0, 171, 20)),
           yticks=[0.5, 1.0, 1.5, 2.0], zero="")
    bars(c, E, H)
    c.segment((MED, 0), (MED, 2.45), color="ink", dash="dashed", width=0.9)
    c.segment((MEAN, 0), (MEAN, 2.15), color="ink", dash="dashed", width=0.9)
    c.text((MED, 2.45), "median 31.5", pos="above left", size="footnotesize")
    c.text((MEAN, 2.15), "mean 42.1", pos="right", size="footnotesize")
    c.text((0, 2.95), r"\% per ppb", pos="above right", size="footnotesize")
    c.text((175.3, 0.08), "ppb", pos="above left", size="footnotesize")
