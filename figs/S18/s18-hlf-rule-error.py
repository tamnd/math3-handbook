"""S18, Chapter 10, fig:hlf-rule-error (03-hlf-rule-of-70.md).

(a) For p = 2..20: dots at the exact doubling time T(p) = ln 2 / ln(1 + p/100), with the curves 70/p and 72/p.
(b) The errors 70/p - T and 72/p - T for p = 2..20, with the zero line.
"""
import math

from mhb.figlib import FULL, figure

T = lambda p: math.log(2) / math.log(1 + p / 100)
PS = list(range(2, 21))
E70 = [(p, 70 / p - T(p)) for p in PS]
E72 = [(p, 72 / p - T(p)) for p in PS]
assert all(-0.35 < e < 0 for _, e in E70)
assert abs(E72[6][1]) < 0.01 and E72[6][0] == 8
assert max(e for _, e in E72) < 1.0


@figure("s18-hlf-rule-error", size=(FULL * 0.9, 2.0), panels=2, share=False, aspect="auto", alt="Left: dots for the exact doubling time at the rates 2 to 20 percent, falling from 35 to 3.8, with the curves 70 over p and 72 over p close to the dots. Right: the errors. The errors of the rule of 70 are small and negative. The errors of the rule of 72 fall from about 1 at 2 percent through 0 at 8 percent to about minus 0.2 at 20 percent.")
def fig(a, b):
    a.axes(0, 21, 0, 37, xlabel="p", ylabel="T", xticks=[5, 10, 15, 20], yticks=[10, 20, 30])
    a.function(lambda p: 70 / p, 1.9, 20, color="series2")
    a.function(lambda p: 72 / p, 1.9, 20, color="series3", dash="dashed")
    a.points([(p, T(p)) for p in PS], color="series1", r=1.2)
    a.label((4, 70 / 4), "70/p", pos="above right", size="footnotesize", color="series2", math=False)
    a.caption = "doubling times"
    b.axes(0, 21, -0.55, 1.1, xlabel="p", ylabel="", xticks=[5, 10, 15, 20], yticks=[-0.3, 0, 0.5, 1],
           origin=(0, -0.55), zero="")
    b.segment((0, 0), (21, 0), color="muted", dash="dotted")
    b.path(E70, color="series2")
    b.points(E70, color="series2", r=1.1)
    b.path(E72, color="series3", dash="dashed")
    b.points(E72, color="series3", r=1.1)
    b.label((3, E72[1][1]), "72/p - T", pos="right", size="footnotesize", color="series3", math=False)
    b.label((14, E70[12][1]), "70/p - T", pos="below", size="footnotesize", color="series2", math=False)
    b.caption = "errors"
