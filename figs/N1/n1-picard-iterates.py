"""N1, Chapter 17, fig:ode-picard-iterates. Picard iterates for y' = y, y(0) = 1.

The iteration phi_{n+1}(x) = 1 + integral from 0 to x of phi_n gives phi_n(x) = 1 + x + ... + x^n/n!, the
partial sums of the exponential series (ex:ode-picard-exp). The figure draws phi_0, ..., phi_4 on [-2, 2] and
e^x in colour. The method: the program builds the iterates by integrating polynomials exactly (coefficient
lists), checks that they are the partial sums, and checks the error bound |e^x - phi_4(x)| <= e/5! = 0.0227 on
[-1, 1] from thm:taylor-lagrange, with the true largest error e - phi_4(1) = 0.00995.
"""

import math

from mhb.figlib import WIDE, figure, style


def picard(n):
    coeffs = [1.0]
    out = [list(coeffs)]
    for _ in range(n):
        coeffs = [1.0] + [a / (k + 1) for k, a in enumerate(coeffs)]
        out.append(list(coeffs))
    return out


IT = picard(4)
for n, co in enumerate(IT):
    assert len(co) == n + 1 and all(abs(a - 1 / math.factorial(k)) < 1e-15 for k, a in enumerate(co))


def ev(co):
    return lambda x: sum(a * x ** k for k, a in enumerate(co))


assert round(math.e / 120, 3) == 0.023
err = max(abs(math.exp(k / 1000) - ev(IT[4])(k / 1000)) for k in range(-1000, 1001))
assert err <= math.e / 120 and abs(err - (math.e - ev(IT[4])(1))) < 1e-12 and round(err, 5) == 0.00995

ALT = ("The curve e^x on [-2, 2] and five polynomials. The constant 1 is a flat line, the line 1 + x is the "
       "tangent at 0, and the polynomials of degree 2, 3 and 4 hug e^x over longer and longer stretches; the one "
       "of degree 4 is close to e^x over the whole window.")


@figure("n1-picard-iterates", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def picard_iterates(c):
    x0, x1, y0, y1 = -2, 2, -1.2, 7.6
    c.view(x0 - 0.35, x1 + 0.5, y0 - 1.0, y1 + 0.3)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticks=[-2, -1, 0, 1, 2], yticks=[0, 1, 2, 3, 4, 5, 6, 7],
           origin=(x0, y0))
    dashes = ["dotted", "dashed", "dash dot", "dotted", "solid"]
    for n, co in enumerate(IT):
        c.function(ev(co), x0, x1, n=200, color="ink", width=style.CTRL if n < 4 else style.VECTOR, dash=dashes[n])
        c.label((x1, ev(co)(x1)), rf"\varphi_{n}", pos="right", size="footnotesize")
    c.function(math.exp, x0, x1, n=200, color="accent", width=style.CURVE)
    c.label((1.9, math.exp(1.9)), "e^x", pos="left", color="accent", size="footnotesize")
