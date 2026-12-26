"""D4, Chapter 1, fig:fmm-property-b. Lower and upper bounds for m(k).

The plot is of m / 2^k on a logarithmic scale with base 2, for k = 2, ..., 14. The dashed line is the lower bound
2^(k-1) of thm:fmm-property-b-lower. The dots are the numbers M_k = ceil(v ln 2 / p) of thm:fmm-property-b-upper,
with v = k^2 for even k, v = k^2 + 1 for odd k, and p = 2 C(v/2, k) / C(v, k). The upper line is k^2 2^k and the
lower one (1/2) sqrt(e) ln 2 k^2 2^k. Hollow dots mark m(2) = 3 and m(3) = 7. The program checks M_2 = 9, M_3 = 42
and M_4 = 145, that 2^(k-1) < M_k < k^2 2^k for each k, and that M_k / (k^2 2^k) is within 0.03 of the constant at
k = 14.
"""

import math

from mhb.figlib import FULL, figure


def upper(k):
    v = k * k if k % 2 == 0 else k * k + 1
    p = 2 * math.comb(v // 2, k) / math.comb(v, k)
    return math.ceil(v * math.log(2) / p)


M = {k: upper(k) for k in range(2, 15)}
assert (M[2], M[3], M[4]) == (9, 42, 145)
C = math.sqrt(math.e) * math.log(2) / 2
for k, m in M.items():
    assert 2 ** (k - 1) < m < k * k * 2 ** k
assert abs(M[14] / (14 * 14 * 2 ** 14) - C) < 0.03
L2 = math.log2

ALT = ("A plot of bounds on m(k) divided by 2^k against k from 2 to 14, on a logarithmic scale. A dashed level line "
       "at 1/2 is the lower bound. Two curves rise slowly, the upper one for k^2 and the lower one for 0.57 k^2. "
       "Dots for the upper bound of the random construction lie on the lower curve. Hollow dots at k = 2 and 3 mark "
       "the true values 3 and 7.")


@figure("d4-fmm-property-b", size=(FULL, 2.4), panels=1, share=False, aspect="auto", alt=ALT)
def property_b(a):
    a.axes(1.5, 14, -1.5, 8, xlabel="k", ylabel="", xticks=[2, 4, 6, 8, 10, 12, 14], yticks=[-1, 0, 2, 4, 6, 8],
           yticklabels=[r"$\frac12$", "$1$", "$4$", "$16$", "$64$", "$256$"], origin=(1.5, -1.5), zero="",
           over=0.4)
    a.segment((2, -1), (14, -1), color="muted", dash="dashed", width=0.8)
    a.function(lambda k: 2 * L2(k), 2, 14, color="series3", width=1.0)
    a.function(lambda k: 2 * L2(k) + L2(C), 2, 14, color="series2", width=1.0)
    for k, m in M.items():
        a.point((k, L2(m / 2 ** k)), color="series1", r=1.7)
    for k, m in ((2, 3), (3, 7)):
        a.point((k, L2(m / 2 ** k)), hollow=True, r=2.6)
    a.label((14, 2 * L2(14)), r"k^2", pos="right", size="footnotesize")
    a.label((14, 2 * L2(14) + L2(C)), r"\tfrac12\sqrt e\ln 2\, k^2", pos="right", size="footnotesize")
    a.label((14, -1), r"\tfrac12", pos="right", size="footnotesize")
