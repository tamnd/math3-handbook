"""D9, Chapter 10, fig:mjst-quotient. The cut test of Section 10.7. Panel (a): for -1 <= rho <= 1 the probability
(1 - rho)/2 that a dictator passes (dashed) and the bound arccos(rho)/pi for functions without influential bits
(solid). Panel (b): the quotient q(rho) = (arccos(rho)/pi) / ((1 - rho)/2) on [-1, 0], with the dashed line q = q*
and a dot at rho*. The vertical axis of panel (b) shows q - 0.86, stretched by 5.

theta* is found by bisection of k(theta) = 1 - cos(theta) - theta sin(theta) on [pi/2, pi]. The program checks
theta* = 2.33112237, rho* = -0.68915774, q* = 0.87856720, four values of q, and that q
on a fine grid of [-1, 0) is never below q*.
"""

import math

from mhb.figlib import figure, style


def q(r):
    return (math.acos(r) / math.pi) / ((1 - r) / 2)


lo, hi = math.pi / 2, math.pi
while hi - lo > 1e-15:
    mid = (lo + hi) / 2
    if 1 - math.cos(mid) - mid * math.sin(mid) < 0:
        lo = mid
    else:
        hi = mid
TH = (lo + hi) / 2
RS = math.cos(TH)
QS = q(RS)
assert abs(TH - 2.33112237) < 1e-8 and abs(RS + 0.68915774) < 1e-8 and abs(QS - 0.87856720) < 1e-8
for r, v in ((-0.25, 0.92869), (-0.5, 8 / 9), (-0.689, 0.87857), (-0.9, 0.90151)):
    assert abs(q(r) - v) < 5e-6, (r, q(r))
for k in range(1, 100000):
    assert q(-1 + k * 1e-5) > QS - 1e-12

RA = [-1 + 0.01 * k for k in range(201)]
GOOD = [(r, math.acos(max(-1.0, min(1.0, r))) / math.pi) for r in RA]
DICT = [(r, (1 - r) / 2) for r in RA]
B0, SC = 0.86, 5.0
RB = [-1 + 0.005 * k for k in range(200)]
QUOT = [(r, SC * (q(r) - B0)) for r in RB]

ALT = ("Two panels. Left: axes rho from -1 to 1 and probability from 0 to 1. A dashed straight line falls from 1 at "
       "rho = -1 to 0 at rho = 1; a solid curve falls from 1 to 0 too, below the line for negative rho and above it "
       "for positive rho; they cross at one half at rho = 0. Right: axes rho from -1 to 0 and q from 0.86 to 1. A "
       "curve starts at 1, dips to a dot at rho = -0.689, q = 0.8786, on a dashed horizontal line, and rises back "
       "to 1 at rho = 0.")


@figure("d9-mjst-quotient", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(a, b):
    a.axes(-1, 1, 0, 1, xlabel=r"\rho", ylabel="", xticks=[-1, 0, 1], yticks=[0.5, 1], origin=(-1, 0), zero="",
           over=0.1)
    a.curve(DICT, color="series2", dash="dashed")
    a.curve(GOOD, color="series1")
    b.axes(-1, 0, 0, 0.7, xlabel=r"\rho", ylabel="q", xticks=[-1, -0.5, 0], yticks=[0.1, 0.3, 0.5, 0.7],
           yticklabels=["0.88", "0.92", "0.96", "1.00"], origin=(-1, 0), zero="", over=0.06)
    b.segment((-1, SC * (QS - B0)), (0, SC * (QS - B0)), color="muted", width=style.CONSTR, dash="dashed")
    b.curve(QUOT, color="series1")
    b.point((RS, SC * (QS - B0)))
