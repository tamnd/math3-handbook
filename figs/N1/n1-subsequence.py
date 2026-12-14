"""N1, Chapter 3, fig:cpl-subsequence. Two subsequences of one sequence, with different limits.

The sequence a_n = (-1)^n (1 + 1/n) for n = 1 to 20. The even terms a_2, a_4, a_6 and so on form the subsequence
b_k = a_{2k} = 1 + 1/(2k), which tends to 1 (filled points). The odd terms form a_{2k-1} = -(1 + 1/(2k - 1)),
which tends to -1 (hollow points). Since the two subsequences have different limits, the sequence diverges. The
method: the program checks the formulas for the two subsequences.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return (-1) ** n * (1 + Fraction(1, n))


assert all(a(2 * k) == 1 + Fraction(1, 2 * k) and a(2 * k - 1) == -(1 + Fraction(1, 2 * k - 1)) for k in range(1, 50))
NMAX = 20

ALT = ("A plot over n = 1 to 20. Filled points at the even n lie above the axis and fall toward a dashed line at "
       "height 1; the first three are labelled k = 1, 2, 3. Hollow points at the odd n lie below the axis and rise "
       "toward a dashed line at height -1.")


@figure("n1-subsequence", size=(FULL, 2.3), aspect="auto", alt=ALT)
def subsequence(c):
    c.axes(0, NMAX + 0.5, -2.2, 1.9, xlabel="n", ylabel="a_n", xticks=[1, 2, 4, 6, 10, 15, 20], yticks=[-1, 1])
    for y in (1, -1):
        c.segment((0, y), (NMAX + 0.5, y), color="muted", width=style.CTRL, dash="dashed")
    for n in range(1, NMAX + 1):
        if n % 2 == 0:
            c.point((n, float(a(n))), r=1.6, color="accent")
        else:
            c.point((n, float(a(n))), r=1.6, color="ink", hollow=True)
    for k in (1, 2, 3):
        c.label((2 * k, float(a(2 * k))), f"k = {k}", pos="above", color="accent", size="footnotesize", gap=3)
    c.label((NMAX + 0.5, 1.45), "b_k = a_{2k} \\to 1", pos="left", color="accent", size="footnotesize")
    c.label((NMAX + 0.5, -1.55), "a_{2k-1} \\to -1", pos="left", size="footnotesize")
