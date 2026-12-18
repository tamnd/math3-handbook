"""P3, Chapter 5, fig:wconv-boundary. Point masses at 1/n and the set (0, 1], whose boundary holds the limit.

Panel (a) is the line from -0.2 to 1.2 with the atoms of the laws delta_{1/n} for n = 1, ..., 8, the set A = (0, 1]
drawn as a thick segment that is open at 0, and the atom of the limit delta_0 at the boundary point 0. Panel (b)
plots delta_{1/n}(A) = 1 against n, with the value delta_0(A) = 0 of the limit as a dashed line, and the values
of a bounded continuous f(x) = max(0, 1 - 2x) at 1/n, which tend to f(0) = 1. The program checks these values.
"""

from mhb.figlib import FULL, figure

NS = range(1, 9)
F = [max(0.0, 1 - 2 / n) for n in NS]
assert F[0] == 0 and abs(F[-1] - 0.75) < 1e-12

ALT = ("Two panels. (a) A number line from -0.2 to 1.2 with dots at 1, 1/2, 1/3 and so on crowding toward 0, a thick "
       "segment from 0 to 1 with a hollow end at 0, and a larger dot at 0 for the limit. (b) Points at height 1 for "
       "n from 1 to 8, a dashed line at height 0 for the limit, and a second row of points that rise from 0 "
       "toward 1.")


@figure("p3-wconv-boundary", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def boundary(a, b):
    a.axes(-0.2, 1.2, -0.4, 0.6, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=(), origin=(-0.2, 0),
           over=0.12)
    a.segment((0, 0.12), (1, 0.12), color="series2", width=1.6)
    a.point((0, 0.12), hollow=True, color="series2", r=2.0)
    a.point((1, 0.12), color="series2", r=2.0)
    a.label((0.5, 0.12), r"A = (0, 1]", pos="above", size="footnotesize")
    for n in NS:
        a.point((1 / n, 0), color="series1", r=1.4)
    a.point((0, 0), color="ink", r=2.4)
    a.label((0, -0.05), r"\delta_0", pos="below left", size="footnotesize")
    a.caption = r"atoms at $1/n$"
    b.axes(0, 8.6, -0.2, 1.2, xlabel="n", ylabel="", xticks=[2, 4, 6, 8], yticks=[0, 0.5, 1], origin=(0, -0.2),
           over=0.5)
    b.segment((0, 0), (8.6, 0), color="ink", dash="dashed")
    for n, f in zip(NS, F):
        b.point((n, 1), color="series2", r=1.6)
        b.point((n, f), color="series1", r=1.4, hollow=True)
    b.label((8.2, 1), r"\delta_{1/n}(A)", pos="above left", size="footnotesize")
    b.label((8.2, 0.75), r"f(1/n)", pos="below left", size="footnotesize")
    b.caption = r"$\delta_{1/n}(A) = 1$, $\delta_0(A) = 0$"
