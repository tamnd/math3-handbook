"""N3, Chapter 14, fig:sw-opening.

The function |x| on [-1, 1] and the polynomials p_n(x^2) for n = 1, 2, 3, where p_0 = 0 and
p_(n+1)(t) = p_n(t) + (t - p_n(t)^2)/2 are the polynomials of N1 that tend to sqrt(t) on [0, 1]. The degrees of
p_n(x^2) are 2, 4 and 8.

The method: the program evaluates the iteration at each point, and checks that the largest errors on a grid are
0.5, 0.2590 and 0.1761, taken near x = 1, 0.539 and 0.376 (and at the mirror points).
"""

from mhb.figlib import FULL, figure


def p(n, t):
    v = 0.0
    for _ in range(n):
        v += (t - v * v) / 2
    return v


XS = [-1 + 2 * j / 4000 for j in range(4001)]
ERR = {n: max(abs(x) - p(n, x * x) for x in XS) for n in (1, 2, 3)}
assert [round(ERR[n], 4) for n in (1, 2, 3)] == [0.5, 0.259, 0.1761]
XMAX = {n: max(XS, key=lambda x, n=n: abs(x) - p(n, x * x)) for n in (1, 2, 3)}
assert [round(abs(XMAX[n]), 2) for n in (1, 2, 3)] == [1.0, 0.54, 0.38]
assert all(abs(x) - p(n, x * x) >= 0 for n in (1, 2, 3) for x in XS)
ALT = ("A V-shaped graph of |x| on [-1, 1] in grey, and three smooth U-shaped curves below it, labelled by their "
       "degrees 2, 4 and 8. Each lies under the V, and the curves come closer to the V as the degree grows.")


@figure("n3-sw-opening", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def opening(a):
    a.axes(-1.1, 1.1, 0, 1.08, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[0.5, 1],
           xticklabels=["-1", "0", "1"], yticklabels=[r"\tfrac12", "1"])
    a.polyline([(-1, 1), (0, 0), (1, 1)], color="muted", width=1.6)
    for n, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        a.function(lambda x, n=n: p(n, x * x), -1, 1, n=240, color=col, width=1.0)
    a.label((0.55, p(1, 0.3025)), r"\deg 2", pos="below right", size="footnotesize", color="series1")
    a.label((-0.62, p(2, 0.3844)), r"\deg 4", pos="below left", size="footnotesize", color="series2")
    a.label((-0.18, p(3, 0.0324) + 0.02), r"\deg 8", pos="above left", size="footnotesize", color="series3")
    a.label((0.85, 0.85), "|x|", pos="above left", size="footnotesize", color="muted")
