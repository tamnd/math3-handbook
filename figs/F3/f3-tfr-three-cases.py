"""F3, Chapter 4, fig:tfr-three-cases. A function F defined by recursion with three cases, drawn over the ordinals up
to omega + 2. The values F(n) for the naturals rise toward a bound, the value at the limit omega is their supremum,
and after the limit each value comes from the one before it.

The program takes F(n) = 0.4 + 1.6 (1 - 0.6^n), F(omega) = 2 and F(omega + m) = 2 + 0.45 m, and checks that F(omega) is the
least number at or above all F(n), up to the sampling.
"""

from mhb.figlib import FULL, figure, tint

N = 12


def xn(n):
    return 3.4 * (1 - 0.72 ** n)


FN = [0.4 + 1.6 * (1 - 0.6 ** n) for n in range(N)]
SUP = 2.0
assert all(a < b < SUP for a, b in zip(FN, FN[1:]))
assert SUP - FN[-1] < 0.01
AFTER = [SUP + 0.45 * m for m in range(3)]

ALT = ("A graph with the ordinals on the horizontal axis and the values F on the vertical axis. Dots for F(0), F(1), "
       "F(2) and so on rise and crowd toward a dashed horizontal line. At the place of omega a ring in the accent "
       "colour sits on the dashed line: F(omega) is the supremum of the earlier values. Two more dots, F(omega + 1) "
       "and F(omega + 2), each rise a step above the one before.")


@figure("f3-tfr-three-cases", size=(FULL * 0.7, 2.0), alt=ALT)
def three_cases(c):
    c.axes(0, 5.2, 0, 3.2, xlabel=r"\alpha", ylabel=r"F(\alpha)", xticks=(), yticks=(), zero="")
    c.path([(0.0, SUP), (3.4, SUP)], color="accent", width=0.5, dash="dashed")
    for n in range(N):
        c.point((xn(n), FN[n]), r=1.6 if n < 7 else 1.0)
    for n in range(3):
        c.tick((xn(n), 0.0), (0, 1))
        c.label((xn(n), 0.0), str(n), pos="below", size="footnotesize")
    c.tick((3.4, 0.0), (0, 1))
    c.label((3.4, 0.0), r"\omega", pos="below", size="footnotesize")
    c.point((3.4, SUP), color="accent", hollow=True, r=2.4)
    c.label((3.4, SUP), r"F(\omega) = \sup_{n < \omega} F(n)", pos="above left", color="accent", size="small")
    for m in (1, 2):
        xm = 3.4 + 0.75 * m
        c.point((xm, AFTER[m]))
        c.tick((xm, 0.0), (0, 1))
        c.label((xm, 0.0), rf"\omega + {m}", pos="below", size="footnotesize")
    c.label((xn(0), FN[0]), "F(0)", pos="above right", size="small")
