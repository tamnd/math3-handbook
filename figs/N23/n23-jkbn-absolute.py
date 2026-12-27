"""N23, Chapter 13, fig:jkbn-absolute. The numbers n E_n(|x|) for n = 4, 6, ..., 50, the constant of Bernstein and 1/(2 sqrt(pi)).

EVEN has E_n(|x|) for n = 2, 4, ..., 50, computed by the exchange method with 40 digits as E_(n/2)(sqrt x) on [0, 1].
"""

import math

from mhb.figlib import figure

EVEN = [0.125, 0.0676208992778, 0.0459290620669, 0.0346897280844, 0.0278451185536, 0.0232473264554, 0.0199487817828, 0.0174680523497,
        0.0155350365228, 0.0139866216886, 0.0127185416949, 0.0116610596718, 0.0107657790121, 0.00999806636378, 0.00933248688955,
        0.00874994224863, 0.00823581403333, 0.00777872353931, 0.00736968177068, 0.00700149361901, 0.00666833178171, 0.00636542657898,
        0.00608883649472, 0.00583527595706, 0.00560198436905]
BETA = 0.2801694990
HALF = 1 / (2 * math.sqrt(math.pi))
PTS = [(2 * i + 2, (2 * i + 2) * e) for i, e in enumerate(EVEN)][1:]

assert all(a[1] < b[1] < BETA for a, b in zip(PTS, PTS[1:]))
assert abs(HALF - 0.28209) < 1e-5 and abs(PTS[-1][1] - 0.28010) < 5e-6 and abs(BETA - 0.28017) < 1e-6

ALT = ("Dots over n from 4 to 50. The first one is at 0.2705. The next ones rise quickly, and from n = 20 on they lie close below a "
       "solid level line at 0.2802. A dashed level line at 0.2821 lies clearly above the solid one.")


@figure("n23-jkbn-absolute", size=(4.77, 2.3), aspect="auto", alt=ALT)
def absolute(c):
    c.axes(0, 51.5, 0.2695, 0.2832, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[0.27, 0.274, 0.278, 0.282], over=0.0004,
           zero="", origin=(0, 0.2695))
    c.segment((0, BETA), (51, BETA), color="series1", width=1.0)
    c.segment((0, HALF), (51, HALF), color="series2", width=1.0, dash="dashed")
    c.points(PTS, color="series1", r=1.7)
