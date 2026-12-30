"""C23, Chapter 1, fig:popu-census. The census counts of the United States from 1790 to 1990 and the logistic curve
through the counts of 1790, 1850 and 1910, as Pearl and Reed (1920) drew it.

The counts are those of the Census Bureau, Measuring America (2002), Appendix A, page A-1, in millions. The curve
uses the three counts rounded to thousands, as Pearl and Reed did, and the program checks K = 197.27 and the value
148.68 of the curve in 1950, the numbers of the text and of examples/C23/growth.
"""

import math

from mhb.figlib import FULL, figure

COUNTS = {1790: 3.929214, 1800: 5.308483, 1810: 7.239881, 1820: 9.633822, 1830: 12.866020, 1840: 17.069458,
          1850: 23.191876, 1860: 31.443321, 1870: 38.558371, 1880: 50.155783, 1890: 62.979766, 1900: 76.303387,
          1910: 91.972266, 1920: 105.710620, 1930: 122.775046, 1940: 131.669275, 1950: 151.325798,
          1960: 179.323175, 1970: 203.302031, 1980: 226.542199, 1990: 248.718301}
P0, P1, P2 = 3.929, 23.192, 91.972
K = (2 * P0 * P1 * P2 - P1 ** 2 * (P0 + P2)) / (P0 * P2 - P1 ** 2)
R = -math.log((K / P1 - 1) / (K / P0 - 1)) / 60


def x(year):
    return K / (1 + (K / P0 - 1) * math.exp(-R * (year - 1790)))


assert abs(K - 197.27) < 0.005 and abs(x(1950) - 148.68) < 0.005 and abs(x(1910) - P2) < 1e-9
assert COUNTS[1970] > K and COUNTS[1960] - x(1960) > 20

ALT = ("Dots for the population of the United States in millions at each census from 1790 to 1990, and an S-shaped "
       "curve through the dots of 1790, 1850 and 1910. A dashed horizontal line marks the level K = 197.27 that the "
       "curve approaches. Up to 1950 the dots lie near the curve. After 1950 they rise above it, and from 1970 on "
       "they are above the dashed line.")


@figure("c23-popu-census", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def census(c):
    c.axes(1780, 2000, 0, 260, xlabel="\\text{year}", ylabel="x", xticks=[1800, 1850, 1900, 1950, 2000],
           yticks=[50, 100, 150, 200, 250], over=4, origin=(1780, 0), zero="")
    c.segment((1780, K), (2000, K), color="muted", dash="dashed")
    c.label((1785, K), "K = 197.27", pos="above right", size="footnotesize", color="muted")
    c.curve([(float(y), x(y)) for y in range(1790, 2001, 2)], color="series1")
    for y, p in COUNTS.items():
        c.point((y, p), r=1.4)
    for y in (1790, 1850, 1910):
        c.point((y, COUNTS[y]), r=2.2, color="series1")
    c.text((1955, 120), "curve", size="footnotesize", color="series1", pos="below right")
    c.text((1955, 240), "census", size="footnotesize", pos="left")
