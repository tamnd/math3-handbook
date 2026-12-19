"""N1, Chapter 5, fig:cont-limit-at-infinity. A function that comes close to a level as x grows.

f(x) = (2x + 1)/(x + 1) = 2 - 1/(x + 1) tends to 2 as x tends to infinity. For epsilon = 0.2 the band |y - 2| < 0.2 is
shaded, and the graph stays in it for x > M = 4, since 1/(x + 1) < 0.2 exactly when x > 4. The program checks the
threshold.
"""

from mhb.figlib import WIDE, figure, style

EPS, M = 0.2, 4.0


def f(x):
    return (2 * x + 1) / (x + 1)


assert all(abs(f(M + 0.01 * k) - 2) < EPS for k in range(1, 3000)) and abs(abs(f(M) - 2) - EPS) < 1e-12


@figure("n1-limit-at-infinity", size=(WIDE, 2.1), aspect="auto", alt="A curve that rises toward a dashed level line at height 2 and stays inside a shaded band past x = M.")
def at_infinity(c):
    c.axes(0, 21, 0, 2.4, xlabel="x", ylabel="y", xticks=[M, 10, 20], xticklabels=[r"$M$", "10", "20"],
           yticks=[1, 2 - EPS, 2, 2 + EPS], yticklabels=["1", "", "2", ""])
    c.region([(M, 2 - EPS), (20, 2 - EPS), (20, 2 + EPS), (M, 2 + EPS)], color="accent", k=0.85)
    c.segment((0, 2), (20, 2), color="muted", width=style.CTRL, dash="dashed")
    c.segment((M, 0), (M, 2 + EPS), color="muted", width=style.CONSTR, dash="dashed")
    c.function(f, 0, 20, color="accent")
    c.brace((20.3, 2 + EPS), (20.3, 2), r"\varepsilon", size="footnotesize")
