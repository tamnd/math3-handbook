"""A20, Chapter 5, fig:afla-extension. A central extension 0 -> Z -> E -> L -> 0 drawn with dim L = dim Z = 1:
E = L + Z is the plane, pi is the projection to the horizontal axis, and the fibres pi^{-1}(x) = x + Z are the vertical
lines. Two linear sections are drawn: s(x) = (x, 0) and s'(x) = s(x) + mu(x) with mu(x) = x / 2. The program computes
the points s(x) and s'(x) for x = -2, ..., 2, and checks that pi(s(x)) = pi(s'(x)) = x and that s'(x) - s(x) = mu(x)
lies in Z (first coordinate 0)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

MU = Fraction(1, 2)
XS = range(-2, 3)


def s(x):
    return (Fraction(x), Fraction(0))


def s2(x):
    return (Fraction(x), MU * x)


def pi(p):
    return p[0]


assert all(pi(s(x)) == x and pi(s2(x)) == x for x in XS)
assert all(s2(x)[0] - s(x)[0] == 0 and s2(x)[1] - s(x)[1] == MU * x for x in XS)

ALT = ("A horizontal line s(L), with filled dots at the integers x = -2 to 2, and five vertical lines through these "
       "dots, the fibres of the projection pi; the leftmost is labelled pi^{-1}(-2). A second line s'(L) of slope one "
       "half through the origin carries filled dots s'(x) on the same fibres. At x = 2 a vertical arrow goes from s(2) "
       "up to s'(2) and is labelled mu(2). A downward arrow at the right is labelled pi.")


@figure("a20-afla-extension", size=(FULL, 2.4), aspect="equal", alt=ALT)
def draw(c):
    c.view(-3.6, 4.2, -1.75, 1.75)
    for x in XS:
        c.segment((x, -1.5), (x, 1.5), color="muted", width=0.5)
    c.segment((-2.6, 0), (2.6, 0), color="ink", width=0.8)
    c.segment((-2.6, -1.3), (2.6, 1.3), color="accent", width=0.8)
    for x in XS:
        c.point(s(x), r=2.0)
        c.point(s2(x), r=2.0, color="accent")
    c.label((2.6, 0), r"s(L)", pos="right", size="scriptsize")
    c.label((2.6, 1.3), r"s'(L)", pos="right", size="scriptsize")
    c.arrow((2.0, 0.08), (2.0, 0.92), color="ink")
    c.label((2.0, 0.5), r"\mu(2)", pos="right", size="scriptsize")
    c.label((-2.0, 1.5), r"\pi^{-1}(-2)", pos="above", size="scriptsize")
    c.arrow((3.6, 0.9), (3.6, -0.9), color="ink")
    c.label((3.6, 0), r"\pi", pos="right", size="scriptsize")
