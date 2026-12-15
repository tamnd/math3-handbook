"""N1, Chapter 16, fig:elem-exp-growth. On a logarithmic scale, e^x overtakes x^10 at x = 35.77 and stays ahead.

The plot shows log10 of e^x and of x^10 for x from 0.5 to 50. The curves meet twice: near x = 1.118 and near
x = 35.772. Between them x^10 is larger; after the second crossing e^x wins for good, as
prop:exp-dominates-polynomials says. The method: the program finds both crossings by bisection on
x - 10 ln x and checks them against the values 1.1183255916 and 35.7715206396 given in the text.
"""

import math

from mhb.figlib import WIDE, figure, style


def g(x):
    return x - 10 * math.log(x)


def root(a, b):
    for _ in range(200):
        m = (a + b) / 2
        if (g(a) > 0) == (g(m) > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


X1, X2 = root(1, 1.5), root(30, 40)
assert abs(X1 - 1.1183255916) < 1e-9 and abs(X2 - 35.7715206396) < 1e-9
assert abs(math.exp(35) / 35 ** 10 - 0.575) < 1e-3 and abs(math.exp(40) / 40 ** 10 - 22.4) < 0.05
L = math.log(10)

ALT = ("Two curves on axes where the height is log base 10. The straight line log10(e^x) and the bending curve "
       "log10(x^10) cross near x = 1.12, the curve stays above the line until x = 35.77, and there the line "
       "crosses it again and stays above.")


@figure("n1-exp-growth", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def exp_growth(c):
    c.axes(0, 50, -4, 22, xlabel="x", ylabel="", xticks=[10, 20, 30, 40], yticks=[-4, 0, 5, 10, 15, 20],
           yticklabels=[r"10^{-4}", "1", r"10^{5}", r"10^{10}", r"10^{15}", r"10^{20}"])
    c.function(lambda x: 10 * math.log10(x), 0.4, 50, n=400, color="ink", width=style.VECTOR, dash="dashed")
    c.function(lambda x: x / L, 0, 50, color="accent")
    for x in (X1, X2):
        c.point((x, x / L), r=1.6)
    c.segment((X2, 0), (X2, X2 / L), color="muted", width=style.CONSTR, dash="dotted")
    c.label((X2, 0), "35.77", pos="below", size="footnotesize")
    c.label((X1, X1 / L), "1.12", pos="below right", size="footnotesize")
    c.label((48, 48 / L), "e^x", pos="above left", color="accent", size="footnotesize")
    c.label((48, 10 * math.log10(48)), "x^{10}", pos="below", size="footnotesize")
