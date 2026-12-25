"""N1, Chapter 12, fig:tech-partial-fractions. A rational function as the sum of two simple parts.

f(x) = (3x + 1)/((x - 1)(x + 2)) = (4/3)/(x - 1) + (5/3)/(x + 2). The program checks the split at many points in
fractions, and the value 2/3 + 1/3 = 1 at x = 3.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style


def q(a, b):
    """a/b, or infinity at a pole, so that the sampler cuts the graph there."""
    return a / b if b != 0 else float("inf")


def f(x):
    return q(3 * x + 1, (x - 1) * (x + 2))


def p1(x):
    return q(Fr(4, 3), x - 1) if isinstance(x, Fr) else q(4 / 3, x - 1)


def p2(x):
    return q(Fr(5, 3), x + 2) if isinstance(x, Fr) else q(5 / 3, x + 2)


for k in range(-40, 41):
    x = Fr(k, 7)
    if x not in (1, -2):
        assert f(x) == p1(x) + p2(x)
assert p1(Fr(3)) == Fr(2, 3) and p2(Fr(3)) == Fr(1, 3) and f(Fr(3)) == 1

Y = 4.0


@figure("n1-partial-fractions", size=(FULL, 2.4), aspect="auto", alt="The graph of a rational function with poles at x = -2 and x = 1, drawn dark, and the graphs of its two simple parts, each with one of the poles, drawn in grey, the one with the pole at x = 1 solid and the one with the pole at x = -2 dashed. At x = 3 the dark height 1 is the sum of the heights 2/3 and 1/3.")
def partial_fractions(c):
    c.axes(-5, 5, -Y, Y, xlabel="x", ylabel="y", xticks=[-4, -2, 1, 3, 4], yticks=[-2, 1, 2], origin=(-5, 0),
           xticklabels=["", "", "", "3", "4"])
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    c.label((-4, 0), "-4", pos="above", size="footnotesize", gap=2.6)
    c.label((-2, 0), "-2", pos="above left", size="footnotesize", gap=2.6)
    for x0 in (-2, 1):
        c.segment((x0, -Y), (x0, Y), color="muted", width=style.CONSTR, dash="dotted")
    c.function(p1, -5, 5, n=400, ymax=Y, color="muted")
    c.function(p2, -5, 5, n=400, ymax=Y, color="muted", dash="dashed")
    c.function(f, -5, 5, n=600, ymax=Y)
    c.segment((3, 0), (3, 1), color="ink", width=style.CONSTR, dash="dotted")
    c.point((3, 1))
    c.point((3, 2 / 3), r=1.4, color="muted")
    c.point((3, 1 / 3), r=1.4, color="muted")
    c.label((4.4, f(4.4)), r"f", pos="above", size="footnotesize")
    c.label((0.6, p1(0.6)), r"\tfrac{4/3}{x - 1}", pos="left", size="footnotesize")
    c.label((-1.2, p2(-1.2)), r"\tfrac{5/3}{x + 2}", pos="above right", size="footnotesize")
