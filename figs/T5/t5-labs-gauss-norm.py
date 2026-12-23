"""T5, Chapter 1, fig:labs-gauss-norm. The Gauss norm of 2x^2 + x + 2 over Q_2 on a logarithmic scale.

With s = log2 r the term a_i x^i has the logarithmic size i s - v_2(a_i). The program computes the corners of the
largest one of these lines.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

V = [1, 0, 1]  # the 2-adic orders of the coefficients of 1, x, x^2
corners = []
for i in range(3):
    for j in range(i):
        s = F(V[i] - V[j], i - j)
        if i * s - V[i] == max(k * s - V[k] for k in range(3)):
            corners.append((s, i * s - V[i]))
assert corners == [(-1, -1), (1, 1)]

ALT = ("Three straight lines over log2 of r: a horizontal line at height minus 1, a line of slope 1 through 0, and a "
       "line of slope 2 through 0 and minus 1. The upper edge is thick. It has a corner at the point (-1, -1), where r "
       "is one half, and one at the point (1, 1), where r is 2.")


@figure("t5-labs-gauss-norm", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.5, 3.6, -3.5, 3.6)
    c.axes(-3.2, 3.2, -3.0, 3.2, xlabel=r"\log_2 r", ylabel="", bare="0")
    for i, (a, b) in enumerate(((-3.0, 2.9), (-2.8, 2.9), (-0.95, 1.95))):
        c.segment((a, i * a - V[i]), (b, i * b - V[i]), color="muted", width=0.8, dash="dashed")
    top = [(-3.0, -1.0), *[(float(x), float(y)) for x, y in corners], (1.95, 2.9)]
    c.polyline(top, color="accent", width=2.0)
    for x, y in corners:
        c.point((float(x), float(y)), color="accent", r=2.4)
    c.label((-1, -1), r"r = \tfrac12", pos="above left", size="footnotesize", gap=3)
    c.label((1, 1), r"r = 2", pos="above left", size="footnotesize", gap=3)
    c.label((2.9, -1), "2", pos="right", size="footnotesize", color="muted")
    c.label((2.9, 2.9), "x", pos="right", size="footnotesize", color="muted")
    c.label((1.95, 2.9), "2x^2", pos="above", size="footnotesize", color="muted")
