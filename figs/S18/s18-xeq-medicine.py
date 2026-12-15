"""S18, Chapter 9, fig:xeq-medicine (05-xeq-inequalities.md).

The part 0.8^n left after n hours, n = 14..24, against the line 0.01. First n below: 21 (bound 20.64).
"""
import math

from mhb.figlib import FULL, figure

B = math.log(0.01) / math.log(0.8)
assert abs(B - 20.64) < 0.005
first = min(n for n in range(40) if 0.8 ** n < 0.01)
assert first == 21 and abs(0.8 ** 20 - 0.0115) < 1e-4 and abs(0.8 ** 21 - 0.0092) < 1e-4
S = 1000  # the y-axis shows thousandths


@figure("s18-xeq-medicine", size=(FULL * 0.85, 2.1), aspect="auto", alt="Dots for the part 0.8 to the n left after n hours, for n from 14 to 24, falling from about 0.044 to about 0.005. A dashed line at 0.01 separates them: the dots up to n = 20 are above it, and from n = 21 on they are below it and drawn in another color.")
def medicine(c):
    c.axes(13, 25, 0, 50, xlabel="n", ylabel="", xticks=[14, 16, 18, 20, 21, 22, 24], yticks=[10, 20, 30, 40],
           yticklabels=["0.01", "0.02", "0.03", "0.04"], origin=(13, 0), zero="")
    c.segment((13, 10), (25, 10), color="muted", dash="dashed")
    for n in range(14, 25):
        v = 0.8 ** n * S
        col = "series1" if n < first else "series2"
        c.segment((n, 0), (n, v), color="light")
        c.point((n, v), color=col)
    c.segment((B, 0), (B, 10), color="muted", dash="dotted")
    c.label((B, 10), "20.64", pos="above", color="muted", size="footnotesize")
