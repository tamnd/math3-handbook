"""A5, Chapter 9, fig:quin-x5-roots. The roots of x^5 - 4x + 2 and complex conjugation.

Left: the graph of f = x^5 - 4x + 2 on [-1.75, 1.6], crossing the axis three times, with the critical points
+-(4/5)^(1/4), where f has the values 2 +- (16/5)(4/5)^(1/4). Right: the five roots, numbered alpha_1 < alpha_2 <
alpha_3 on the real axis and alpha_4, alpha_5 = conj(alpha_4). The program checks the roots, the critical values
and the sign values of the text, and that conjugation fixes alpha_1, alpha_2, alpha_3 and swaps alpha_4, alpha_5.
"""

import numpy as np

from mhb.figlib import FULL, figure

F = [1, 0, 0, 0, -4, 2]


def f(x):
    return x ** 5 - 4 * x + 2


RS = np.roots(F)
REAL = sorted(z.real for z in RS if abs(z.imag) < 1e-9)
CPX = sorted((z for z in RS if abs(z.imag) > 1e-9), key=lambda z: -z.imag)
assert len(REAL) == 3 and len(CPX) == 2
assert np.allclose(REAL, [-1.518512, 0.508499, 1.243596], atol=1e-6)
assert abs(CPX[0] - (-0.116792 + 1.438448j)) < 1e-6 and abs(CPX[1] - CPX[0].conjugate()) < 1e-12
CRIT = (4 / 5) ** 0.25
assert abs(CRIT - 0.945742) < 1e-6
assert abs(f(-CRIT) - 5.02637) < 1e-5 and abs(f(CRIT) + 1.02637) < 1e-5
assert [f(x) for x in (-2, -1, 0, 1, 2)] == [-22, 5, 2, -1, 26]
ROOTS = REAL + CPX
# conjugation as a permutation of the numbered roots
PERM = [min(range(5), key=lambda j: abs(ROOTS[j] - complex(z).conjugate())) for z in ROOTS]
assert PERM == [0, 1, 2, 4, 3]

ALT = ("Two panels. Left: the graph of x to the fifth minus 4 x plus 2. It rises from below, crosses the x-axis near "
       "minus 1.52, reaches a peak of about 5 at minus 0.95, falls through the axis near 0.51 to a dip of about "
       "minus 1 at 0.95, and rises through the axis near 1.24. The graph is drawn at a quarter of its height. Hollow dots mark the peak and the dip. Right: the "
       "complex plane with alpha 1, alpha 2, alpha 3 on the real axis and alpha 4, alpha 5 above and below it near "
       "minus 0.12 plus or minus 1.44 i. A double arrow to their left joins alpha 4 and alpha 5.")


@figure("a5-quin-x5-roots", size=(FULL, 2.4), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def roots(a, b):
    a.axes(-1.8, 1.65, -0.6, 1.6, xlabel="x", ylabel="y", xticks=(-1, 1), xticklabels=("-1", ""), yticks=(1,), yticklabels=("4",),
           zero="")
    # The curve dips below the axis at 1, so the label 1 sits above it.
    a.label((1, 0), "1", pos="above right", size="footnotesize", gap=3)
    a.function(lambda x: f(x) / 4, -1.72, 1.6, n=300, ymax=1.6)
    for r in REAL:
        a.point((r, 0), color="accent", r=2.2)
    for x in (-CRIT, CRIT):
        a.point((x, f(x) / 4), color="ink", hollow=True, r=2.0)
        a.helper((x, 0), (x, f(x) / 4))
    a.caption = r"$y = x^5 - 4x + 2$, scaled by $1/4$"

    b.axes(-2.0, 1.8, -1.8, 1.8, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(-1, 1),
           yticks=(-1, 1), zero="")
    pos = ["above left", "above right", "above right", "right", "right"]
    for i, z in enumerate(ROOTS):
        b.point((z.real, z.imag), r"\alpha_" + str(i + 1), pos=pos[i], color="accent", r=2.3, lcolor="ink",
                size="footnotesize")
    z = CPX[0]
    b.arrow((z.real - 0.3, z.imag - 0.2), (z.real - 0.3, -z.imag + 0.2), color="ink", both=True, width=0.6)
    b.label((z.real - 0.3, 0.55), r"(4\ 5)", pos="left", size="footnotesize")
    b.caption = r"conjugation swaps $\alpha_4, \alpha_5$"
