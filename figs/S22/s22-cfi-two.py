"""S22, Chapter 9, fig:cfi-two (06-cfi-difference.md).

Two invented independent polls of 500 adults each: 52% use the bus every week in year 1 and 60% in year 2.
Left: the two 95% intervals p-hat +- 1.96 sqrt(p-hat (1 - p-hat) / 500); they overlap from 0.557 to 0.564.
Right: the 95% interval for the difference, 0.08 +- 1.96 sqrt(SE1^2 + SE2^2), from 0.019 to 0.141; it does not
contain 0.
"""
import math

from mhb.figlib import FULL, figure

N1, P1, N2, P2 = 500, 0.60, 500, 0.52          # invented data
SE1 = math.sqrt(P1 * (1 - P1) / N1)
SE2 = math.sqrt(P2 * (1 - P2) / N2)
M1, M2 = 1.96 * SE1, 1.96 * SE2
D = P1 - P2
MD = 1.96 * math.sqrt(SE1 ** 2 + SE2 ** 2)
assert [round(x, 3) for x in (P1 - M1, P1 + M1, P2 - M2, P2 + M2)] == [0.557, 0.643, 0.476, 0.564]
assert [round(x, 3) for x in (MD, D - MD, D + MD)] == [0.061, 0.019, 0.141]
assert P2 + M2 > P1 - M1 and D - MD > 0       # the intervals overlap, but the difference interval misses 0


def bar(k, lo, hi, mid, y, color):
    k.segment((lo, y), (hi, y), color=color, width=1.6)
    k.segment((lo, y - 0.12), (lo, y + 0.12), color=color, width=1.0)
    k.segment((hi, y - 0.12), (hi, y + 0.12), color=color, width=1.0)
    k.point((mid, y), color="ink", r=2.0)


@figure("s22-cfi-two", size=(FULL, 1.6), panels=2, share=False, aspect="auto", alt="Two panels. Left: two horizontal 95% intervals on a scale from 0.45 to 0.67. Year 2 has the estimate 0.60 and the interval from 0.557 to 0.643; year 1 has 0.52 and the interval from 0.476 to 0.564. A shaded strip marks their overlap from 0.557 to 0.564. Right: one interval for the difference on a scale from -0.05 to 0.17, with the estimate 0.08 and the interval from 0.019 to 0.141. A dashed vertical line at 0 lies to the left of the whole interval.")
def two(a, b):
    a.axes(0.45, 0.67, 0, 3, xticks=[0.45, 0.50, 0.55, 0.60, 0.65], yticks=(), xlabel=r"p", ylabel="",
           origin=(0.45, 0), zero="", over=0.01)
    a.polygon([(P1 - M1, 0), (P2 + M2, 0), (P2 + M2, 2.7), (P1 - M1, 2.7)], fill="light", color=None)
    bar(a, P1 - M1, P1 + M1, P1, 2, "accent")
    bar(a, P2 - M2, P2 + M2, P2, 1, "muted")
    a.text((P1, 2.35), "year 2", pos="above", size="footnotesize")
    a.text((P2, 1.35), "year 1", pos="above", size="footnotesize")
    a.caption = "two intervals"
    b.axes(-0.05, 0.17, 0, 3, xticks=[-0.05, 0, 0.05, 0.10, 0.15], yticks=(), xlabel=r"p_2 - p_1", ylabel="",
           origin=(-0.05, 0), zero="", over=0.01)
    b.segment((0, 0), (0, 2.7), color="muted", dash="dashed")
    bar(b, D - MD, D + MD, D, 1.5, "accent")
    b.caption = "the difference"
