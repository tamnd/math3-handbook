"""A3, Chapter 10, fig:solv-quintic-roots. The quintic x^5 - 4x + 2 has three real roots and two complex roots.

The program finds the five roots with numpy and checks that exactly three are real, near -1.5185, 0.5085 and
1.2436, and that the other two form a conjugate pair near -0.1168 +- 1.4384 i. It also checks the values at the
critical points +-(4/5)^(1/4): about 5.03 on the left and -1.03 on the right. The left panel is the real graph and
the right panel shows the roots in the complex plane, where complex conjugation swaps the pair and fixes the rest.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return x ** 5 - 4 * x + 2


ROOTS = np.roots([1, 0, 0, 0, -4, 2])
REAL = sorted(z.real for z in ROOTS if abs(z.imag) < 1e-9)
CPLX = sorted((z for z in ROOTS if abs(z.imag) >= 1e-9), key=lambda z: z.imag)
assert len(REAL) == 3 and len(CPLX) == 2
assert [round(x, 4) for x in REAL] == [-1.5185, 0.5085, 1.2436]
assert abs(CPLX[0] - CPLX[1].conjugate()) < 1e-9
assert round(CPLX[1].real, 4) == -0.1168 and round(CPLX[1].imag, 4) == 1.4384
CRIT = (4 / 5) ** 0.25
assert f(-CRIT) > 5 and f(CRIT) < -1

ALT = ("Left: the graph of x^5 - 4x + 2 for x from -1.65 to 1.6, drawn with the vertical axis shrunk by a factor 3. It rises to a local maximum near 5 at x about "
       "-0.95, falls to a local minimum near -1 at x about 0.95, and crosses the x-axis three times. Right: the "
       "complex plane with three roots on the real axis and two conjugate roots above and below it, joined by a "
       "dashed vertical segment that complex conjugation swaps.")


@figure("a3-solv-quintic-roots", size=(FULL, 3.2), panels=2, alt=ALT)
def quintic(*cs):
    c, d = cs
    k = 1 / 3                       # vertical scale: one unit of the picture is 3 units of y
    c.axes(-1.8, 1.8, -1.3, 2.1, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1, 2],
           yticklabels=["-3", "3", "6"])
    c.function(lambda x: k * f(x), -1.65, 1.6, n=200, color="series1")
    for x in REAL:
        c.point((x, 0), color="series2", r=1.8)
    c.point((-CRIT, k * f(-CRIT)), color="series3", r=1.4)
    c.point((CRIT, k * f(CRIT)), color="series3", r=1.4)
    c.label((-CRIT, k * f(-CRIT)), r"\approx 5.03", pos="above", size="scriptsize")
    c.label((CRIT, k * f(CRIT)), r"\approx -1.03", pos="below", size="scriptsize")
    d.axes(-1.9, 1.7, -1.9, 1.9, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=[-1, 1], yticks=(),
           halo=True)
    for x in REAL:
        d.point((x, 0), color="series2", r=1.8)
    a, b = CPLX[1].real, CPLX[1].imag
    d.segment((a, -b), (a, b), color="muted", dash="dashed")
    d.point((a, b), color="series4", r=1.8)
    d.point((a, -b), color="series4", r=1.8)
    d.label((a, b), r"z", pos="left", size="footnotesize")
    d.label((a, -b), r"\bar z", pos="left", size="footnotesize")
