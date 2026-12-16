"""P2, Chapter 12, fig:nlm-noncentral (05-nlm-quadratic-forms.md). Noncentral chi-squared densities with 3 degrees of
freedom.

The densities of chi^2(3, lambda) for lambda = 0, 2, 5, 10 are Poisson mixtures of central densities (nlmkit). The
program checks the upper 5 percent point 7.8147 (printed as 7.815) of chi^2(3), and the areas 0.05, 0.192, 0.441 and 0.761 to its right
of ex:nlm-chi-squared-power, by integration, and that each density has the mean 3 + lambda to within 0.01.
"""

import numpy as np
from nlmkit import ncx2_pdf, tail

from mhb.figlib import FULL, figure, style

LAMS = [0, 2, 5, 10]
CRIT = 7.8147279
POWER = [tail(lambda x, l=lam: ncx2_pdf(x, 3, l), CRIT) for lam in LAMS]
assert [round(p, 3) for p in POWER] == [0.05, 0.192, 0.441, 0.761]
XS = np.linspace(0, 80, 16001)
for lam in LAMS:
    m = np.trapezoid([x * ncx2_pdf(x, 3, lam) for x in XS], XS)
    assert abs(m - 3 - lam) < 0.01
ALT = ("Four skewed density curves on the positive axis. As lambda grows from 0 to 10, the curve moves right and gets "
       "lower and wider. A dashed vertical line at 7.815 cuts off a small right tail of the first curve and most of "
       "the last.")


@figure("p2-nlm-noncentral", size=(FULL, 2.2), aspect="auto", alt=ALT)
def noncentral(a):
    a.axes(0, 26, 0, 0.26, xlabel="x", ylabel="", xticks=[0, 5, 10, 15, 20, 25], yticks=[0.1, 0.2],
           origin=(0, 0), zero="", over=0.02)
    a.segment((CRIT, 0), (CRIT, 0.25), color="muted", width=style.CTRL, dash="dashed")
    a.label((CRIT, 0.25), r"7.815", pos="above", size="footnotesize", color="muted")
    for i, lam in enumerate(LAMS):
        col = f"series{i + 1}"
        a.function(lambda x, l=lam: ncx2_pdf(x, 3, l), 0.001, 26, n=300, color=col, width=style.CURVE,
                   dash=style.SERIES_DASH[i])
        a.point((3 + lam, 0), color=col, r=1.8)
        y = 0.22 - 0.03 * i
        a.segment((18, y), (19.5, y), color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        a.label((19.7, y), rf"\lambda = {lam},\ \text{{power}}\ {POWER[i]:.3f}", pos="right", size="footnotesize",
                color=col)
