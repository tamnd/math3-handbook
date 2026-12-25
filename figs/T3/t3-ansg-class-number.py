"""T3, Chapter 8, fig:ansg-class-number. The class numbers h(D) for the fundamental discriminants -2000 <= D < 0.

The program counts reduced forms and checks the nine discriminants with h(D) = 1."""
from math import pi, sqrt

from _ansg import H, NEGATIVE
from mhb.figlib import FULL, figure

ONE = [D for D in NEGATIVE if H[-D] == 1]
assert sorted(ONE, reverse=True) == [-3, -4, -7, -8, -11, -19, -43, -67, -163]
TOP = max(H[-D] for D in NEGATIVE)
below = sum(H[-D] < sqrt(-D) / pi for D in NEGATIVE)
assert TOP <= 60 and 0 < below < len(NEGATIVE) / 2
ALT = (f"Points for the fundamental discriminants from -2000 to 0, with h(D) upward. The cloud spreads from 0 at the right to "
       f"heights between 6 and {TOP} at the left end. A dashed curve, the root of |D| divided by pi, runs through its lower part and reaches "
       "14 at the left. Nine points at the height 1 near the right end have circles. The one farthest to the left is at -163.")


@figure("t3-ansg-class-number", size=(FULL * 0.95, 2.9), aspect="auto", alt=ALT)
def class_number(c):
    c.axes(-20, 0, 0, 20, xlabel="D", ylabel="h(D)", xticks=[-20, -15, -10, -5, 0], origin=(-20, 0), over=0.7,
           xticklabels=["-2000", "-1500", "-1000", "-500", "0"], yticks=[k / 3 for k in range(10, 61, 10)],
           yticklabels=[str(k) for k in range(10, 61, 10)], zero="")
    c.points([(D / 100, H[-D] / 3) for D in NEGATIVE], color="accent", r=0.9)
    c.curve([(-k / 5, sqrt(20 * k) / pi / 3) for k in range(101)], color="ink", dash="dashed", width=1.1)
    for D in ONE:
        c.point((D / 100, 1 / 3), color="ink", hollow=True, r=2.4)
        c.point((D / 100, 1 / 3), color="accent", r=0.9)
    c.label((-1.63, 0), "-163", pos="below", size="footnotesize", gap=2.6)
