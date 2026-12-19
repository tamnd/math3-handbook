"""N1, Chapter 10, fig:ri-area-problem. The area under a graph, and the signed area of a graph that crosses the axis.

(a) The function f(x) = 0.6 + 1.4 x - 0.75 x^2 + 0.12 x^3 on [a, b] = [0.4, 3.6] is positive, and the region between
its graph and the x-axis is shaded. Its area is the number that the chapter defines. (b) The function
g(x) = 0.6 (x - 1)(x - 2.6) on [0, 3.4] is positive on [0, 1) and on (2.6, 3.4] and negative between. The integral
counts the regions above the axis with the sign + and the region below with the sign -. The program checks the signs
on a grid and the exact integrals with fractions: the integral of f is 4.27008 and the integral of g is 0.68.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

A, B = 0.4, 3.6


def f(x):
    return 0.6 + 1.4 * x - 0.75 * x * x + 0.12 * x ** 3


def g(x):
    return 0.6 * (x - 1) * (x - 2.6)


GRID = [A + (B - A) * i / 640 for i in range(641)]
assert min(f(x) for x in GRID) > 1
assert all(g(x) > 0 for x in [i / 100 for i in range(100)]) and all(g(x) < 0 for x in [1 + i / 100 for i in range(1, 160)])


def prim_f(x):
    return F(3, 5) * x + F(7, 10) * x ** 2 - F(1, 4) * x ** 3 + F(3, 100) * x ** 4


def prim_g(x):
    return F(3, 5) * (x ** 3 / 3 - F(18, 10) * x ** 2 + F(26, 10) * x)


assert prim_f(F(18, 5)) - prim_f(F(2, 5)) == F(13344, 3125)
assert prim_g(F(17, 5)) - prim_g(F(0)) == F(17, 25)


@figure("n1-area-problem", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: the region under a wavy positive curve between two points a and b is shaded. Right: a parabola that dips below the axis; the two parts above the axis are marked plus and the part below is marked minus.")
def area_problem(p, q):
    p.axes(0, 3.9, 0, 2.3, xlabel="x", ylabel="y", xticks=[A, B], xticklabels=[r"$a$", r"$b$"], yticks=[1, 2])
    xs = [A + (B - A) * i / 200 for i in range(201)]
    p.region([(A, 0)] + [(x, f(x)) for x in xs] + [(B, 0)], k=0.75)
    p.segment((A, 0), (A, f(A)), color="muted", width=0.4)
    p.segment((B, 0), (B, f(B)), color="muted", width=0.4)
    p.function(f, 0.2, 3.75)
    p.label((2.0, 0.65), "A = ?", pos="center")
    p.label((3.75, f(3.75)), "y = f(x)", pos="right", color="accent", size="footnotesize")
    p.caption = "the area under a graph"
    q.axes(0, 3.6, -0.6, 1.7, xlabel="x", ylabel="y", xticks=[1, 2.6, 3.4], xticklabels=["1", "", "3.4"], yticks=[1])
    q.label((2.6, 0), "2.6", pos="below right", size="footnotesize", gap=2.6)
    xs1 = [i / 100 for i in range(101)]
    xs2 = [1 + 1.6 * i / 160 for i in range(161)]
    xs3 = [2.6 + 0.8 * i / 80 for i in range(81)]
    q.region([(0, 0)] + [(x, g(x)) for x in xs1], k=0.75)
    q.region([(1, 0)] + [(x, g(x)) for x in xs2], color="grey", k=0.7)
    q.region([(2.6, 0)] + [(x, g(x)) for x in xs3] + [(3.4, 0)], k=0.75)
    q.function(g, 0, 3.45)
    q.label((0.3, 0.35), "+", pos="center")
    q.label((1.8, -0.17), "-", pos="center")
    q.label((3.15, 0.25), "+", pos="center")
    q.caption = "a signed area"
