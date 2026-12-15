"""N1, Chapter 7, fig:der-difference-quotient. The difference quotient as the slope of a secant.

The graph of f(x) = 1/2 + x^2/4 - x^3/50 with the points (a, f(a)) and (a + h, f(a + h)) for a = 1 and h = 2. The run h
and the rise f(a + h) - f(a) are the legs of a right triangle, marked with braces; the secant is the hypotenuse.
The program checks that f rises on [1, 3], so the rise is positive.
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return 0.5 + x * x / 4 - x ** 3 / 50


A, H = 1.0, 2.0
B = A + H
RISE = f(B) - f(A)
assert all(f(A + k * 0.01) < f(A + (k + 1) * 0.01) for k in range(200))
assert abs(RISE - (2.25 + 0.5 - 0.54 - 0.73)) < 1e-12


@figure("n1-difference-quotient", size=(WIDE, 2.3), alt="A rising curve with two marked points above x = a and x = a + h, joined by a straight secant line. A horizontal brace marks the run h and a vertical brace marks the rise f(a + h) - f(a).")
def difference_quotient(c):
    c.axes(-0.2, 4.0, -0.2, 2.6, xticks=[A, B], xticklabels=["a", "a + h"], yticks=())
    c.function(f, -0.1, 3.9, color="ink", width=style.CURVE)
    m = RISE / H
    c.function(lambda x: f(A) + m * (x - A), 0.2, 3.8, color="accent", width=style.VECTOR)
    c.segment((A, 0), (A, f(A)), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((B, 0), (B, f(B)), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((A, f(A)), (B, f(A)), color="muted", width=style.CONSTR, dash="dashed")
    c.brace((B, f(A)), (A, f(A)), "h", size="footnotesize")
    c.brace((B, f(B)), (B, f(A)), "f(a + h) - f(a)", size="footnotesize")
    c.point((A, f(A)), "(a, f(a))", pos="above left", size="footnotesize")
    c.point((B, f(B)), "(a + h, f(a + h))", pos="above left", size="footnotesize")
