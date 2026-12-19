"""A4, Chapter 1, fig:rng-evaluation. Evaluation at 2, the homomorphism R[x] -> R that sends f to f(2).

The graphs of x - 2, x^2 - 4 = (x - 2)(x + 2) and x^3 - 2x^2 - x + 2 = (x - 2)(x^2 - 1) all pass through the point
(2, 0): these polynomials are in the kernel, and each is a multiple of x - 2. The graphs of x^2 + 1 and of x cross the
dashed line x = 2 at 5 and 2, their images. The program checks the factorizations and the values at 2.
"""

from mhb.figlib import WIDE, figure, style


def p1(x):
    return x - 2


def p2(x):
    return x * x - 4


def p3(x):
    return x ** 3 - 2 * x * x - x + 2


def q1(x):
    return x * x + 1


def q2(x):
    return x


for t in [-2.0, -0.5, 0.3, 1.7, 3.1]:
    assert abs(p2(t) - (t - 2) * (t + 2)) < 1e-12 and abs(p3(t) - (t - 2) * (t * t - 1)) < 1e-12
assert [f(2) for f in (p1, p2, p3, q1, q2)] == [0, 0, 0, 5, 2]

ALT = ("Axes with x from -2 to 3.2 and y from -4.5 to 6. A dashed vertical line at x = 2. Three curves, a line, a "
       "parabola and a cubic, all cross the x-axis at the point (2, 0), which is ringed; they are labelled x - 2, "
       "x squared minus 4 and (x - 2)(x squared minus 1). Two grey curves, x squared plus 1 and x, cross the dashed "
       "line at heights 5 and 2.")


@figure("a4-rng-evaluation", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def evaluation(c):
    x0, x1, y0, y1 = -2.2, 3.2, -4.6, 6.2
    c.view(x0, x1, y0, y1)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticklabels=["", "0", ""])
    c.label((-2, 0), "-2", pos="below left", size="footnotesize", gap=2.6)
    c.label((2, 0), "2", pos="below right", size="footnotesize", gap=4)
    c.helper((2, y0), (2, y1))
    c.function(p1, x0, x1, ymax=y1, color="accent")
    c.function(p2, x0, x1, ymax=y1, color="accent")
    c.function(p3, -1.2, 2.9, ymax=y1, color="accent")
    c.function(q1, -2.2, 2.25, ymax=y1, color="muted", width=style.VECTOR)
    c.function(q2, x0, 3.0, ymax=y1, color="muted", width=style.VECTOR)
    c.label((3.0, 1.0), "x - 2", pos="below right", size="scriptsize", color="accent")
    c.label((3.12, 5.73), "x^2 - 4", pos="right", size="scriptsize", color="accent")
    c.label((2.85, 6.1), "(x - 2)(x^2 - 1)", pos="above left", size="scriptsize", color="accent")
    c.label((-2.0, q1(-2.0)), "x^2 + 1", pos="left", size="scriptsize", color="muted")
    c.label((-2.0, -2.0), "x", pos="above left", size="scriptsize", color="muted")
    c.point((2, 0), color="ink", hollow=True, r=3.2)
    c.point((2, 5), color="muted")
    c.point((2, 2), color="muted")
    c.label((2, 5), "5", pos="left", size="scriptsize", color="muted")
    c.label((2, 2), "2", pos="above left", size="scriptsize", color="muted")
