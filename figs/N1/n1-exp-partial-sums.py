"""N1, Chapter 16, fig:elem-exp-partial-sums. The partial sums of the exponential series close in on exp.

The partial sums P_n(x) = 1 + x + x^2/2! + ... + x^n/n! for n = 1, 2, 3 and 6 against exp x on [-4, 3]. Near 0
each partial sum is close to exp; farther out more terms are needed. P_n with n odd goes to minus infinity at the
left, P_n with n even stays positive. The method: the program checks P_8(1) against the partial sum 2.71827876984
of the text, checks the values at x = 3 and x = -4 where the labels sit, and the bound |exp x - P_n(x)| <= |x|^(n+1)/(n+1)! * exp(|x|).
"""

import math

from mhb.figlib import FULL, figure, style


def partial(n):
    return lambda x: sum(x ** k / math.factorial(k) for k in range(n + 1))


assert abs(partial(8)(1.0) - 2.71827876984127) < 1e-13
assert [round(partial(n)(3), 2) for n in (1, 2, 3, 6)] == [4, 8.5, 13, 19.41]
assert abs(partial(6)(-4) - 2.1556) < 1e-4 and abs(math.exp(3) - 20.0855) < 1e-4
for n in (1, 2, 3, 6, 8):
    for x in (-4, -2, -0.5, 0.5, 2, 3):
        assert abs(math.exp(x) - partial(n)(x)) <= abs(x) ** (n + 1) / math.factorial(n + 1) * math.exp(abs(x)) + 1e-12

ALT = ("The graph of exp x on [-4, 3] and four polynomials. The line 1 + x touches exp at 0; the polynomials of "
       "degree 2, 3 and 6 follow exp over longer and longer stretches, and the one of degree 6 is close to exp on "
       "most of the window but turns away from it near x = -4.")


@figure("n1-exp-partial-sums", size=(FULL, 2.8), aspect="auto", alt=ALT)
def exp_partial(c):
    x0, x1, y0, y1 = -4, 3, -3, 21
    c.view(x0, x1 + 0.4, y0, y1)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="", xticks=[-4, -3, -2, -1, 1, 2, 3], yticks=[5, 10, 15, 20], origin=(0, y0))
    c.segment((x0, 0), (x1, 0), color="muted", width=style.CONSTR, dash="dashed")
    dashes = {1: "dotted", 2: "dashed", 3: "dash dot", 6: "solid"}
    for n in (1, 2, 3, 6):
        f = partial(n)
        lo = x0 if f(x0) >= y0 else next(x / 100 for x in range(x0 * 100, x1 * 100) if f(x / 100) >= y0)
        c.function(f, lo, x1, n=300, color="ink", width=style.CTRL, dash=dashes[n])
    c.function(math.exp, x0, x1, color="accent")
    for n in (1, 2, 3):
        c.label((x1, partial(n)(x1)), f"P_{n}", pos="right", size="footnotesize")
    c.label((x0, partial(6)(x0)), "P_6", pos="above", size="footnotesize")
    c.label((2.75, math.exp(2.75)), r"\exp", pos="left", color="accent", size="footnotesize")
