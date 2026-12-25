"""N11, Chapter 4, fig:edq-rates. The errors of linear finite elements against the mesh size, on logarithmic scales.

The numbers are the output of the tests in examples/N11/regularity for m = 4, 8, 16, 32, 64. The program checks the
slopes between the last two points: 2, 4/3 and 2 in L^2, and 1, 2/3 and 1 in the energy norm.
"""

import math

from mhb.figlib import FULL, figure

MS = [4, 8, 16, 32, 64]
L2 = {"square": [0.080139, 0.021271, 0.005403, 0.001356, 0.000339],
      "uniform": [0.016037, 0.006637, 0.002717, 0.001103, 0.000445],
      "graded": [0.010615, 0.002921, 0.000774, 0.000201, 0.000051]}
ENERGY = {"square": [0.83858, 0.43180, 0.21754, 0.10898, 0.05451],
          "uniform": [0.19255, 0.12379, 0.07904, 0.05023, 0.03182],
          "graded": [0.14542, 0.07720, 0.04008, 0.02051, 0.01041]}
SLOPES = [(L2, {"square": 2, "uniform": 4 / 3, "graded": 2}), (ENERGY, {"square": 1, "uniform": 2 / 3, "graded": 1})]
for DATA, WANT in SLOPES:
    for NAME, VALUES in DATA.items():
        assert abs(math.log2(VALUES[3] / VALUES[4]) - WANT[NAME]) < 0.05

ALT = ("Two panels with logarithmic axes; h goes from 1/64 to 1/4. In each panel three rows of five marks lie close "
       "to dashed lines. (a) Errors in L^2 between 0.00005 and 0.1. The dots and the squares follow steep parallel "
       "lines, and the circles a less steep line. It lies above the squares and crosses the line of the dots near "
       "h = 1/40. (b) Energy errors between 0.01 and 1. The dots are highest, then the circles, then the squares.")


@figure("n11-edq-rates", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    lx = math.log2
    for c, (data, want), low, high, ticks in ((one, SLOPES[0], 0.00003, 0.13, [0.0001, 0.001, 0.01, 0.1]),
                                              (two, SLOPES[1], 0.007, 1.2, [0.01, 0.1, 1])):
        c.axes(-6.6, -1.6, lx(low), lx(high), xlabel="h", ylabel="", origin=(-6.6, lx(low)), xticks=[-6, -4, -2],
               xticklabels=[r"\tfrac{1}{64}", r"\tfrac{1}{16}", r"\tfrac14"], yticks=[lx(t) for t in ticks],
               yticklabels=["10^{%d}" % round(math.log10(t)) for t in ticks],
               over=0.3)
        for name, values in data.items():
            k, end = want[name], lx(values[4])
            c.segment((-6.3, end - 0.3 * k), (-1.8, end + 4.2 * k), color="muted", width=0.8, dash="dashed")
            for m, v in zip(MS, values):
                p = (-lx(m), lx(v))
                if name == "square":
                    c.point(p, color="ink", r=1.8)
                elif name == "uniform":
                    c.point(p, color="accent", hollow=True, r=2)
                else:
                    mark(c, p, high / low)


def mark(c, p, ratio):
    a, b = 0.075, 0.075 * math.log2(ratio) / 5 * 1.15
    c.polygon([(p[0] - a, p[1] - b), (p[0] + a, p[1] - b), (p[0] + a, p[1] + b), (p[0] - a, p[1] + b)], fill="accent",
              color="accent", width=0.4, layer=3)
