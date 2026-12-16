"""A4, Chapter 2, fig:rquo-complex. The ring R[x]/(x^2 + 1) beside the complex plane.

Each class of R[x]/(x^2 + 1) has one representative a + b x, so the classes form a plane with the axes 1 and alpha, the
class of x. Multiplication by alpha sends a + b alpha to -b + a alpha, since alpha^2 = -1: a quarter turn. The program
checks this on the marked points and checks that the map a + b alpha -> a + bi sends each product to the product.
"""

from mhb.figlib import FULL, figure


def mul(u, v):
    """The product of a + b alpha and c + d alpha, with alpha^2 = -1."""
    a, b = u
    c, d = v
    return (a * c - b * d, a * d + b * c)


ALPHA = (0, 1)
P = (1.5, 0.5)
Q = mul(ALPHA, P)
assert Q == (-0.5, 1.5) and mul(ALPHA, ALPHA) == (-1, 0)
for u in [(1, 2), (P[0], P[1]), (-1, 0.5)]:
    for v in [(0, 1), (2, -1)]:
        w = mul(u, v)
        assert abs(complex(*u) * complex(*v) - complex(*w)) < 1e-12

ALT = ("Two planes side by side. Left: axes labelled 1 and alpha, with the points 1, alpha, alpha squared equal to "
       "minus 1, a point p equal to 1.5 plus 0.5 alpha, and alpha p equal to minus 0.5 plus 1.5 alpha, with a curved "
       "arrow of a quarter turn from p to alpha p. Right: the complex plane with the same points named 1, i, minus 1, "
       "z and i z.")


def plane(c, unit, name, pname, qname, minus):
    c.segment((-1.8, 0), (2.0, 0), color="muted", width=0.5, arrow="->")
    c.segment((0, -0.6), (0, 2.0), color="muted", width=0.5, arrow="->")
    c.point((1, 0), "1", pos="below", r=2.2)
    c.point((0, 1), unit, pos="right", r=2.2, color="accent")
    c.point((-1, 0), minus, pos="below", r=2.2, color="accent")
    c.point(P, pname, pos="right", r=2.2)
    c.point(Q, qname, pos="left", r=2.2)
    c.arc((0, 0), 1.25, 22, 102, color="accent", width=0.7, arrow="->")
    c.text((0.4, -0.45), name, pos="right", size="footnotesize")


@figure("a4-rquo-complex", size=(FULL, 2.0), panels=2, alt=ALT)
def complex_fig(a, b):
    plane(a, r"\alpha", r"classes $a + b\alpha$", r"p", r"\alpha p", r"\alpha^2 = -1")
    plane(b, r"i", r"numbers $a + bi$", r"z", r"iz", r"i^2 = -1")
