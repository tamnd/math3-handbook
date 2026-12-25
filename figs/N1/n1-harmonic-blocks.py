"""N1, Chapter 4, fig:ser-harmonic-blocks. The harmonic series in blocks that each add up to at least 1/2.

The bar of the term 1/k stands over [k - 1, k]. The block j holds the terms 1/k for 2^(j-1) < k <= 2^j: it has
2^(j-1) terms, each at least 1/2^j, so the shaded rectangle of height 1/2^j under the block has area 1/2. The program
checks for j = 1 to 4 that the sum of each block is at least 1/2 and that the rectangle has area exactly 1/2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

J = 4
K = 2 ** J
for j in range(1, J + 1):
    lo, hi = 2 ** (j - 1), 2 ** j
    block = sum(Fraction(1, k) for k in range(lo + 1, hi + 1))
    assert block >= Fraction(1, 2) and (hi - lo) * Fraction(1, hi) == Fraction(1, 2)


@figure("n1-harmonic-blocks", size=(FULL, 2.2), aspect="auto", alt="Bars of height 1/k, grouped in blocks of 1, 2, 4 and 8 bars, each block with a shaded rectangle of area one half. Before these blocks stands the first bar, of height 1, by itself.")
def harmonic_blocks(c):
    c.axes(0, K + 0.3, 0, 1.1, xlabel="k", ylabel="", xticks=[1, 2, 4, 8, 16], yticks=[0.25, 0.5, 1],
           yticklabels=[r"$\tfrac14$", r"$\tfrac12$", "1"])
    for j in range(1, J + 1):
        lo, hi = 2 ** (j - 1), 2 ** j
        h = 1 / hi
        c.region([(lo, 0), (hi, 0), (hi, h), (lo, h)], k=0.7)
    # the first term 1 is a block by itself
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], k=0.7)
    for k in range(1, K + 1):
        y = 1 / k
        c.polygon([(k - 1, 0), (k, 0), (k, y), (k - 1, y)], width=0.5)
    for j in range(1, J + 1):
        lo, hi = 2 ** (j - 1), 2 ** j
        c.segment((hi, 0), (hi, 1.05 if j < J else 0.5), color="muted", width=style.CONSTR, dash="dashed")
        c.label(((lo + hi) / 2, 1 / lo + 0.1 if j > 1 else 0.62), r"\ge \tfrac12", pos="center", size="footnotesize")
