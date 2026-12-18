"""N6, Chapter 5, fig:lint-markov. Markov's inequality as a rectangle under a graph.

f(x) = x^2 on [0, 2] and t = 1. The set {f >= 1} is [1, 2], and the rectangle [1, 2] x [0, 1] of area 1 lies under
the graph, whose area is 8/3. The program checks that the rectangle lies under the graph and the two areas.
"""

from mhb.figlib import FULL, figure


def f(x):
    return x * x


M = 4000
assert all(f(1 + i / M) >= 1 for i in range(M + 1))
assert abs(sum(f(2 * (i + 0.5) / M) for i in range(M)) * 2 / M - 8 / 3) < 1e-6

ALT = ("A parabola rising from 0 to 4 over the interval from 0 to 2, with the area under it lightly shaded. A dashed "
       "horizontal line at height 1 meets the parabola at x = 1. The rectangle from x = 1 to x = 2 and from height 0 "
       "to height 1 is shaded darker, and it lies under the parabola.")


@figure("n6-lint-markov", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def markov(p):
    p.axes(0, 2.2, 0, 4.2, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1, 2, 3, 4], over=0.2)
    p.region([(0, 0)] + [(2 * i / 100, f(2 * i / 100)) for i in range(101)] + [(2, 0)], color="accent", k=0.88)
    p.region([(1, 0), (2, 0), (2, 1), (1, 1)], color="accent", k=0.5, edge="accent", width=0.6)
    p.segment((0, 1), (2.1, 1), color="muted", width=0.6, dash="dashed")
    p.function(f, 0, 2, n=200, color="ink", width=1.2)
    p.label((2.1, 1), "t", pos="right", size="footnotesize")
    p.label((1.5, 0.5), r"t\, m\{f \ge t\}", pos="center", size="footnotesize")
    p.label((1.9, f(1.9)), "x^2", pos="left", size="footnotesize")
