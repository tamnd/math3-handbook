"""D15, Chapter 10, fig:cntg-variance. The relative variance of the product estimator for P_8 against s.

For the path P_8 with its edges in order along the path, the ratios are rho_i = F_{i+1}/F_{i+2} with the Fibonacci
counts 1, 2, 3, 5, ..., 34 (ex:cntg-path8). With exact samples, s X_i is binomial with the parameters s and rho_i, so
the relative variance of the product is prod(1 + (1 - rho_i)/(s rho_i)) - 1, and the bound of thm:cntg-product-estimator
with c = 1 and l = 7 is (1 + 1/s)^7 - 1. The program checks that the exact value is below the bound for all s in the
plot, that at s = 448 the two values are 0.01037 and 0.01573 to four significant digits, that both are below
eps^2/8 = 0.03125 for eps = 1/2, and that 448 = ceil(16 * 7 / eps^2).
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

COUNTS = [1, 2, 3, 5, 8, 13, 21, 34]
RHO = [Fraction(COUNTS[i - 1], COUNTS[i]) for i in range(1, 8)]
assert RHO[0] == Fraction(1, 2) and RHO[-1] == Fraction(21, 34)
assert all(r >= Fraction(1, 2) for r in RHO)
EPS = Fraction(1, 2)
S0 = math.ceil(16 * 7 / EPS ** 2)
assert S0 == 448


def exact(s):
    p = 1.0
    for r in RHO:
        p *= 1 + float(1 - r) / (s * float(r))
    return p - 1


def bound(s):
    return (1 + 1 / s) ** 7 - 1


assert f"{exact(S0):.4g}" == "0.01037" and f"{bound(S0):.4g}" == "0.01573"
LINE = float(EPS ** 2 / 8)
assert LINE == 0.03125 and exact(S0) < bound(S0) < LINE
XS = [10 ** (1 + 3 * k / 300) for k in range(301)]
assert all(exact(s) < bound(s) for s in XS)

ALT = ("A plot with logarithmic axes. The horizontal axis is the number s of samples for each ratio, from 10 to "
       "10000. The vertical axis is the relative variance, from 0.0003 to 1. Two falling straight-looking curves "
       "are drawn. The upper one, solid, is the bound (1 + 1/s)^7 - 1 of the theorem; the lower one, dashed, is the "
       "exact relative variance for the path with eight vertices, below the bound. A horizontal dotted "
       "line marks epsilon squared over 8 = 0.03125. At s = 448 a vertical grey line meets the bound at 0.01573 "
       "and the exact value at 0.01037, both below the dotted line.")


@figure("d15-cntg-variance", size=(4.4, 2.6), aspect="auto", alt=ALT)
def draw(c):
    lg = math.log10
    c.axes(1, 4, -3.5, 0, xlabel="s", ylabel="", xticks=[1, 2, 3, 4],
           xticklabels=["10", "10^2", "10^3", "10^4"], yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.15, origin=(1, -3.5), zero="")
    c.curve([(lg(s), lg(bound(s))) for s in XS], color="series1")
    c.curve([(lg(s), lg(exact(s))) for s in XS], color="series2", dash="dashed")
    c.segment((1, lg(LINE)), (4, lg(LINE)), color="series3", width=style.CTRL, dash="dotted")
    x0 = lg(S0)
    c.segment((x0, -3.5), (x0, lg(bound(S0))), color="muted", width=style.CTRL)
    c.point((x0, lg(bound(S0))), color="series1", r=1.8)
    c.point((x0, lg(exact(S0))), color="series2", r=1.8)
    c.label((x0, -3.5), "448", pos="above right", size="scriptsize", gap=2)
    c.label((1.45, lg(bound(28)) + 0.05), r"(1 + 1/s)^7 - 1", pos="above right", size="footnotesize",
            color="series1")
    c.text((1.55, lg(exact(40)) - 0.08), "exact", pos="below left", size="footnotesize", color="series2")
    c.label((3.9, lg(LINE)), r"\varepsilon^2/8", pos="above", size="footnotesize", color="series3")
