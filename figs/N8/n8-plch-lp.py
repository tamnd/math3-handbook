"""N8, Chapter 6, fig:plch-lp. The exponents of the Hausdorff-Young inequality.

The square of pairs (1/p, 1/q) with 0 <= 1/p, 1/q <= 1. A bound ||f^||_q <= C ||f||_p on S(R) forces
1/p + 1/q = 1 by scaling. On that line, the half 1/2 <= 1/p <= 1 is the Hausdorff-Young inequality, from
(1, 0) (L^1 to L^oo) to (1/2, 1/2) (Plancherel), and the half 0 <= 1/p < 1/2 fails by the chirps. The program
checks that the marked point for p = 4/3 lies on the solid half, and that the chirp exponent 1/4 - 1/(2p) is
positive exactly on the dashed half.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

P43 = (Fr(3, 4), Fr(1, 4))
assert P43[0] + P43[1] == 1 and Fr(1, 2) <= P43[0] <= 1
for k in range(1, 20):
    a = Fr(k, 20)                  # a = 1/p
    assert (Fr(1, 4) - a / 2 > 0) == (a < Fr(1, 2))

ALT = ("The unit square with the axes 1/p and 1/q. The diagonal from (0, 1) to (1, 0) is the line 1/p + 1/q = 1. "
       "Its lower right half, from (1/2, 1/2), marked L^2 to L^2, to (1, 0), marked L^1 to L^infinity, is solid and "
       "labelled holds; it passes through the point for p = 4/3. Its upper left half is dashed and labelled fails.")


@figure("n8-plch-lp", size=(2.9, 2.6), aspect="equal", alt=ALT)
def lp(c):
    c.axes(0, 1, 0, 1, xlabel="", ylabel=r"\frac1q", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"],
           yticks=[0.5, 1], yticklabels=[r"\frac12", "1"], over=0.15)
    c.label((1.15, 0), r"\frac1p", pos="below right", gap=2)
    c.path([(0, 1), (1, 1), (1, 0)], color="light", width=0.6)
    c.segment((0.5, 0.5), (1, 0), color="accent", width=1.4)
    c.segment((0, 1), (0.5, 0.5), color="muted", width=1.0, dash="dashed")
    c.point((1, 0), label=r"L^1 \to L^\infty", pos="above right", color="accent", size="scriptsize", gap=8)
    c.point((0.5, 0.5), label=r"L^2 \to L^2", pos="below left", color="accent", size="scriptsize")
    c.point((float(P43[0]), float(P43[1])), label=r"p = \frac43", pos="below left", size="scriptsize", r=1.4)
    c.text((0.86, 0.36), "holds", pos="center", color="accent", size="scriptsize")
    c.text((0.3, 0.86), "fails", pos="center", color="muted", size="scriptsize")
