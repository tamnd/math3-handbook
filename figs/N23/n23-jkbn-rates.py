"""N23, Chapter 13, fig:jkbn-rates. The best errors of four functions on [-1, 1] for even n from 2 to 32, on logarithmic scales.

The numbers for |x| (ABS, n = 2, 4, ..., 64 in part) and |x|^3 (CUBE) are computed by the exchange method with 34 digits. The errors of
sqrt(1 - x) are sqrt(2) E_2n(|x|), and the errors of 1/(1 + 25 x^2) are (25/52) ((sqrt 26 - 1)/5)^n. The program checks the rates, the
two crossings of the caption and the last crossing near 60.
"""

import math

from mhb.figlib import figure

ABS = {2: 0.125, 4: 0.0676208992778, 6: 0.0459290620669, 8: 0.0346897280844, 10: 0.0278451185536, 12: 0.0232473264554,
       16: 0.0174680523497, 20: 0.0139866216886, 24: 0.0116610596718, 32: 0.00874994224863, 40: 0.00700149361901, 48: 0.00583527595706,
       64: 0.0043769779}
CUBE = {2: 2 / 27, 4: 0.00888347648, 6: 0.00267294658, 8: 0.00113749840, 10: 5.85203181e-4, 12: 3.39625277e-4, 16: 1.43712227e-4,
        20: 7.36883472e-5, 24: 4.26783991e-5, 32: 1.80197481e-5}
ROOT = {n // 2: math.sqrt(2) * e for n, e in ABS.items() if n % 4 == 0}
Q = (math.sqrt(26) - 1) / 5


def pole(n):
    return 25 / 52 * Q ** n


assert all(0.25 <= n * e < 0.2802 for n, e in ABS.items())
assert all(0.19 < n * e < 0.2 for n, e in ROOT.items())
assert all(0.56 < n ** 3 * e < 0.6 for n, e in CUBE.items() if n > 2)
assert pole(2) > max(ABS[2], ROOT[2], CUBE[2])
assert pole(16) > ABS[16] and pole(18) < 0.2796 / 18 and pole(19) > 0.1985 / 19 and pole(20) < ROOT[20] < 0.1985 / 20
assert pole(58) > 0.59 / 58 ** 3 and pole(62) < 0.59 / 62 ** 3

ALT = ("The logarithm of the error over the logarithm of n, for n from 2 to 32. Two nearly parallel rows of dots with solid lines "
       "fall slowly, from about minus 0.9 and minus 1.0 to minus 2.1 and minus 2.2. A third row falls three times as fast, to minus "
       "4.7. A dashed curve starts above all rows near minus 0.5, bends down, and crosses the two upper rows a little beyond the "
       "middle between 10 and 32. It ends at about minus 3.1, far above the third row.")


@figure("n23-jkbn-rates", size=(4.77, 2.9), aspect="auto", alt=ALT)
def rates(c):
    L = math.log10
    c.axes(0.2, 1.56, -5, 0, xlabel="n", ylabel=r"\log_{10}", xticks=[L(n) for n in (2, 4, 8, 16, 32)], xticklabels=["2", "4", "8", "16", "32"],
           yticks=[-4, -3, -2, -1, 0], over=0.12, zero="", origin=(0.2, -5))
    for data, color in ((ABS, "series1"), (ROOT, "series3"), (CUBE, "series1")):
        pts = [(L(n), L(e)) for n, e in sorted(data.items()) if n <= 32]
        c.polyline(pts, color=color, width=0.8)
        c.points(pts, color=color, r=1.8)
    c.function(lambda u: L(pole(10 ** u)), L(2), L(32), n=100, color="series2", width=1.2, dash="dashed")
