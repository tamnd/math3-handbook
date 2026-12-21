"""N7, Chapter 9, fig:fred-opening. The value at 1 of the solution of f - lambda A f = 1 against lambda.

A is the integral operator with the kernel xy. For lambda != 3 the equation has the solution
f(x) = 1 + 3 lambda x / (2 (3 - lambda)), so f(1) = 1 + 3 lambda / (2 (3 - lambda)). The Neumann series converges for
|lambda| < 3 (the norm of A on C[0, 1] is 1/2, its spectral radius 1/3). The program checks the formula against the
linear system of the degenerate kernel, and the ends of the two pieces of the curve, where f(1) = 10 and f(1) = -6.
"""

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = -6.0, 9.0, -6.0, 10.0


def f1(lam):
    return 1 + 3 * lam / (2 * (3 - lam))


for lam in (-5.5, -1.0, 0.5, 2.0, 4.0, 8.5):
    c = 0.5 / (1 - lam / 3)                 # (1 - lambda/3) c = int_0^1 y dy
    assert abs(f1(lam) - (1 + lam * c)) < 1e-12
A_END = 54 / 21                             # f(1) = 10
B_END = 42 / 11                             # f(1) = -6
assert abs(f1(A_END) - Y1) < 1e-12 and abs(f1(B_END) - Y0) < 1e-12
assert abs(f1(-6.0)) < 1e-12 and abs(f1(2.0) - 4) < 1e-12

ALT = ("A graph over lambda from -6 to 9 of the value f(1) of the solution. A shaded vertical band covers lambda "
       "between -3 and 3, where the Neumann series converges. The curve rises from 0 at lambda = -6 through 1 at "
       "lambda = 0 and 4 at lambda = 2, and goes up to infinity as lambda approaches 3. A dashed vertical line marks "
       "lambda = 3. To the right of it the curve comes up from minus infinity and levels off below -1.")


@figure("n7-fred-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.region([(-3, Y0), (3, Y0), (3, Y1), (-3, Y1)], color="accent", k=0.88)
    c.axes(X0, X1, Y0, Y1, xlabel=r"\lambda", ylabel="f(1)", xticks=[-6, -3, 3, 6], yticks=[-5, 5, 10],
           over=0.5, zero="0", bare=("x3",))
    c.segment((3, Y0), (3, Y1), color="muted", width=0.6, dash="dashed")
    c.function(f1, X0, A_END, n=300, color="accent")
    c.function(f1, B_END, X1, n=300, color="accent")
    c.point((2, 4), r=1.5)
    c.label((2, 4), r"\lambda = 2", pos="left", size="scriptsize", gap=3)
    c.label((3, Y1), r"\lambda = 3", pos="right", size="scriptsize", color="muted", gap=3)
    c.text((-1.5, -4.3), "Neumann series", size="scriptsize", color="muted")
