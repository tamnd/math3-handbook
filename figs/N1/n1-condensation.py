"""N1, Chapter 4, fig:ser-condensation. The blocks of the condensation test for a decreasing sequence.

The terms are a_k = 1/k^(3/2), each bar over [k, k + 1]. The block j holds the terms with 2^j <= k < 2^(j+1). Its
first term is the largest, so the block lies under the dashed rectangle of height a_(2^j) and width 2^j: the sum of
the block is at most 2^j a_(2^j). The program checks this inequality for j = 0 to 3.
"""

from mhb.figlib import FULL, figure, style

J = 4
K = 2 ** J


def a(k):
    return k ** -1.5


for j in range(J):
    lo, hi = 2 ** j, 2 ** (j + 1)
    assert sum(a(k) for k in range(lo, hi)) <= (hi - lo) * a(lo)


@figure("n1-condensation", size=(FULL, 2.1), aspect="auto", alt="Bars of a decreasing sequence, grouped in blocks of 1, 2, 4 and 8, each block under a dashed rectangle as high as its first bar.")
def condensation(c):
    c.axes(1, K + 0.3, 0, 1.1, xlabel="k", ylabel="", xticks=[1, 2, 4, 8, 16], yticks=[0.5, 1],
           yticklabels=[r"$\tfrac12$", "1"], origin=(1, 0), zero="")
    for k in range(1, K):
        c.region([(k, 0), (k + 1, 0), (k + 1, a(k)), (k, a(k))], k=0.75)
        c.polygon([(k, 0), (k + 1, 0), (k + 1, a(k)), (k, a(k))], width=0.5)
    for j in range(J):
        lo, hi = 2 ** j, 2 ** (j + 1)
        c.path([(lo, a(lo)), (hi, a(lo)), (hi, 0)], color="accent", width=style.VECTOR, dash="dashed")
        c.label(((lo + hi) / 2, a(lo)), rf"2^{j} a_{{{lo}}}", pos="above", size="footnotesize")
