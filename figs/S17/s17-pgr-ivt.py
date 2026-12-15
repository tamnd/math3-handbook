"""S17, Chapter 10, fig:pgr-ivt (03-pgr-signs.md).

y = x^3 - 2x - 5 on [0, 3.2]; p(2) = -1, p(3) = 16; root near 2.0946.
"""
from mhb.figlib import figure

p = lambda x: x ** 3 - 2 * x - 5
assert p(2) == -1 and p(3) == 16
lo, hi = 2.0, 3.0
for _ in range(40):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if p(m) < 0 else (lo, m)
assert abs(lo - 2.0946) < 1e-4


@figure("s17-pgr-ivt", size=(3.4, 3.2), aspect="auto", alt="The graph of y = x cubed - 2x - 5 for x from 0 to 3.2. It passes below the axis at (2, -1) and above it at (3, 16), and crosses the x-axis once in between, near x = 2.09.")
def ivt(a):
    a.axes(0, 3.3, -7, 18, xticks=[1, 3], yticks=[-5, 5, 10, 15])
    a.function(p, 0, 3.2, n=300, ymax=18, color="accent")
    a.point((2, -1), "(2, -1)", pos="below right", size="footnotesize")
    a.point((3, 16), "(3, 16)", pos="left", size="footnotesize")
    a.point((lo, 0), color="accent")
    a.segment((2, -1), (2, 0), color="muted", dash="dotted")
    a.segment((3, 0), (3, 16), color="muted", dash="dotted")
