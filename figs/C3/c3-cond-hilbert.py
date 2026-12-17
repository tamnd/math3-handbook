"""C3, Chapter 1, fig:cond-hilbert. The condition number of the Hilbert matrix, exact and computed.

For n = 1 to 13 the program computes kappa_inf(H_n) exactly with Fractions, as alg:cond-hilbert-exact does in
Go, and again from an inverse computed in double precision by the Python copy of mat.Inverse. It checks
kappa_inf(H_2) = 27, kappa_inf(H_3) = 748, kappa_inf(H_12) = 288081178160274733/7, a relative error of the
computed value below 10^-3 for n <= 9 and above 10^-2 for n = 12, and that the ratio
kappa_inf(H_12) / kappa_inf(H_11) = 33.4 lies between 33 and (1 + sqrt 2)^4 = 33.97."""

import math
from fractions import Fraction

from _c3 import U, hilbert, kappa_inf, kappa_inf_exact, logaxes
from mhb.figlib import WIDE, figure

N = 13
EXACT = [kappa_inf_exact(hilbert(n, exact=True)) for n in range(1, N + 1)]
COMP = [kappa_inf(hilbert(n)) for n in range(1, N + 1)]
assert EXACT[1] == 27 and EXACT[2] == 748 and EXACT[11] == Fraction(288081178160274733, 7)
REL = [abs(c - float(e)) / float(e) for c, e in zip(COMP, EXACT)]
assert all(r < 1e-3 for r in REL[:9]) and REL[11] > 1e-2, REL
assert 33 < float(EXACT[11] / EXACT[10]) < (1 + math.sqrt(2)) ** 4 < 34

ALT = ("A plot of the condition number of the Hilbert matrix against n from 1 to 13, on a scale of powers of ten. "
       "The exact values (black dots) rise on a nearly straight line, by a factor of about 34 for each step in n, "
       "and pass 1/u near n = 12. The values computed in double precision (accent circles) sit on the dots up to "
       "n = 11 and fall below them at n = 12 and 13. A dashed line marks 1/u.")


@figure("c3-cond-hilbert", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def hilbert_fig(c):
    logaxes(c, 0, 13.5, 0, 19, xlabel="n", xticks=[1, 4, 7, 10, 13], xlog=False, yticks=[0, 4, 8, 12, 16],
            ylabel=r"\kappa_\infty(H_n)")
    c.curve([(0, -math.log10(U)), (13.5, -math.log10(U))], color="ink", width=0.5, dash="dashed")
    c.label((0.3, -math.log10(U)), "1/u", pos="above right", size="footnotesize")
    for n, (e, v) in enumerate(zip(EXACT, COMP), start=1):
        c.point((n, math.log10(v)), r=2.6, color="accent", hollow=True)
        c.point((n, math.log10(float(e))), r=1.1)
    c.label((5, math.log10(float(EXACT[4]))), "exact", pos="below right", math=False, size="footnotesize", gap=5)
    c.label((12, math.log10(COMP[11])), "computed", pos="above left", math=False, size="footnotesize",
            color="accent", gap=5)
