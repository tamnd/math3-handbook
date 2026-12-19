"""N3, Chapter 14, fig:sw-separation.

(a) On [-1, 1], the even polynomials x^2 and x^4 - x^2 + 1/2 take equal values at -a and a, for a = 0.6.
(b) On [0, 1], x^2 is increasing and takes different values at x_1 = 0.3 and x_2 = 0.75.

The method: the program checks the equal values in (a) and the different values in (b).
"""

from mhb.figlib import FULL, figure

A = 0.6
X1, X2 = 0.3, 0.75


def g(x):
    return x ** 4 - x ** 2 + 0.5


assert g(A) == g(-A) and (-A) ** 2 == A ** 2 and X1 ** 2 != X2 ** 2
ALT = ("Two panels. Left: on [-1, 1] a parabola and a W-shaped quartic, both symmetric about the vertical axis; "
       "dashed vertical lines at -a and a meet each curve at two dots of the same height. Right: on [0, 1] the "
       "increasing parabola x squared, with dots at two points x1 and x2 at different heights, marked by dashed "
       "lines to the vertical axis.")


@figure("n3-sw-separation", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def separation(a, b):
    a.axes(-1.1, 1.1, 0, 1.08, xlabel="x", ylabel="", xticks=[-A, A], yticks=[1],
           xticklabels=["-a", "a"], yticklabels=["1"])
    a.function(lambda x: x * x, -1, 1, n=200, color="series1", width=1.0)
    a.function(g, -1, 1, n=200, color="series2", width=1.0)
    for s in (-A, A):
        a.segment((s, 0), (s, max(A * A, g(A))), color="muted", width=0.5, dash="dashed")
        a.point((s, A * A), r=1.5, color="series1")
        a.point((s, g(A)), r=1.5, color="series2")
    a.segment((-A, A * A), (A, A * A), color="series1", width=0.4, dash="dashed")
    a.segment((-A, g(A)), (A, g(A)), color="series2", width=0.4, dash="dashed")
    a.label((0.95, 0.9), "x^2", pos="left", size="footnotesize", color="series1")
    a.label((0, 0.5), r"x^4 - x^2 + \tfrac12", pos="above", size="footnotesize", color="series2", halo=True)
    b.axes(0, 1.1, 0, 1.08, xlabel="x", ylabel="", xticks=[X1, X2, 1], yticks=[1],
           xticklabels=["x_1", "x_2", "1"], yticklabels=["1"])
    b.function(lambda x: x * x, 0, 1, n=200, color="series1", width=1.0)
    for s in (X1, X2):
        b.segment((s, 0), (s, s * s), color="muted", width=0.5, dash="dashed")
        b.segment((0, s * s), (s, s * s), color="muted", width=0.5, dash="dashed")
        b.point((s, s * s), r=1.5, color="series1")
    b.label((0.95, 0.9), "x^2", pos="left", size="footnotesize", color="series1")
