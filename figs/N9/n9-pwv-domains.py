"""N9, Chapter 6, fig:pwv-domains. The domain of dependence of (3, 2) and the range of influence of [1, 2], for c = 1.

The program checks that the lines through (3, 2) with the slopes 1 and -1 meet t = 0 at x = 1 and x = 5, and that each
point of the triangle has its own domain of dependence inside [1, 5].
"""

from mhb.figlib import FULL, figure

X, T = 3.0, 2.0
A, B = X - T, X + T
assert (A, B) == (1.0, 5.0)
for i in range(21):
    for j in range(21):
        t = T * i / 20
        x = (A + t) + (B - A - 2 * t) * j / 20
        assert A - 1e-12 <= x - t and x + t <= B + 1e-12
K0, K1, TOP = 1.0, 2.0, 2.3

ALT = ("Two panels with a horizontal x axis and a vertical t axis. (a) A shaded triangle with its top at the point "
       "(3, 2) and its base from 1 to 5 on the x axis; the base is thick. (b) A shaded strip that begins at the thick "
       "interval from 1 to 2 on the x axis and gets wider upward on both sides, with sides of slope 1.")


@figure("n9-pwv-domains", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="equal", alt=ALT)
def draw(left, right):
    left.axes(0, 5.5, 0, 2.5, xlabel="x", ylabel="t", xticks=[1, 3, 5], yticks=[2], over=0.25, zero="")
    left.region([(A, 0), (B, 0), (X, T)], color="series1")
    left.path([(A, 0), (X, T), (B, 0)], color="series1", width=0.9)
    left.segment((A, 0), (B, 0), color="series1", width=2.2)
    left.point((X, T), color="ink")
    left.label((X, T), "(3, 2)", pos="above", size="footnotesize", gap=3)
    left.caption = "(a)"
    right.axes(-1.4, 4.4, 0, 2.5, xlabel="x", ylabel="t", xticks=[1, 2], yticks=[], over=0.25, zero="")
    right.region([(K0, 0), (K1, 0), (K1 + TOP, TOP), (K0 - TOP, TOP)], color="series2")
    right.segment((K0, 0), (K0 - TOP, TOP), color="series2", width=0.9)
    right.segment((K1, 0), (K1 + TOP, TOP), color="series2", width=0.9)
    right.segment((K0, 0), (K1, 0), color="series2", width=2.2)
    right.label((K0 - 0.75, 0.75), "x = 1 - t", pos="below left", size="scriptsize", gap=2)
    right.label((K1 + 0.95, 0.95), "x = 2 + t", pos="below right", size="scriptsize", gap=2)
    right.caption = "(b)"
