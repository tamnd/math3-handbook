"""A4, Chapter 2, fig:rquo-first-iso. The first isomorphism theorem for rings as a triangle of maps.

Left: a ring homomorphism phi from R to S is the quotient map pi onto R/ker phi followed by the isomorphism phibar onto
im phi, a subring of S. Right: the case of evaluation at i, from R[x] to C, whose kernel is (x^2 + 1). The program
checks the right triangle on a few polynomials: evaluation at i and reduction modulo x^2 + 1 followed by x -> i agree.
"""

from mhb.figlib import FULL, figure


def rem(p):
    """The remainder of p (a list of real coefficients, constant first) on division by x^2 + 1."""
    p = list(p)
    for k in range(len(p) - 1, 1, -1):
        p[k - 2] -= p[k]
        p[k] = 0
    return (p + [0, 0])[:2]


for p in ([1, 0, 1], [0, 0, 0, 1], [2, -1, 3, 4], [5, 0, 0, 0, 1]):
    z = sum(a * 1j ** k for k, a in enumerate(p))
    r = rem(p)
    assert abs(z - (r[0] + r[1] * 1j)) < 1e-12

ALT = ("Two triangles of arrows. Left: an arrow phi from R on the left to im phi, inside S, on the right; an arrow pi "
       "from R down to R over ker phi; and an arrow phi bar from R over ker phi up to im phi, marked as an "
       "isomorphism. Right: the same triangle with R[x], C, and R[x] over the ideal x squared plus 1, with the top "
       "arrow named evaluation at i and the bottom map sending the class of x to i.")


def triangle(c, top_l, top_r, bottom, top, left, right):
    (xl, yt), (xr, _), (xb, yb) = (0, 2), (4, 2), (2, 0)
    c.label((xl, yt), top_l, pos="center")
    c.label((xr, yt), top_r, pos="center")
    c.label((xb, yb), bottom, pos="center")
    c.arrow((xl + 0.55, yt), (xr - 0.75, yt), label=top, pos="above", at=0.5)
    c.arrow((xl + 0.2, yt - 0.3), (xb - 0.45, yb + 0.3), label=left, pos="below left", at=0.5)
    c.arrow((xb + 0.45, yb + 0.3), (xr - 0.2, yt - 0.3), label=right, pos="below right", at=0.5, color="accent")


@figure("a4-rquo-first-iso", size=(FULL, 1.8), panels=2, alt=ALT)
def first_iso(a, b):
    triangle(a, "R", r"\operatorname{im}\varphi \subseteq S", r"R/\ker\varphi", r"\varphi", r"\pi",
             r"\bar\varphi,\ \cong")
    triangle(b, r"\mathbb{R}[x]", r"\mathbb{C}", r"\mathbb{R}[x]/(x^2+1)", r"f \mapsto f(i)", r"\pi",
             r"\bar x \mapsto i")
