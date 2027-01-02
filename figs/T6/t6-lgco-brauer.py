"""T6, Chapter 3, fig:lgco-brauer. The group Br(K) = Q/Z as a circle, with the subgroups (1/n)Z/Z for n = 2, 3, 6.

The program lists the points k/n modulo 1 as fractions and checks that the subgroups for n = 2 and n = 3 lie in the
one for n = 6 and meet only in 0. The point t of Q/Z is at the angle 90 - 360 t degrees, so 0 is at the top and the
points go round clockwise.
"""

from fractions import Fraction
from math import cos, radians, sin

from mhb.figlib import FULL, figure
from mhb.figlib import style


def subgroup(n):
    return {Fraction(k, n) for k in range(n)}


SIX, TWO, THREE = subgroup(6), subgroup(2), subgroup(3)
assert TWO <= SIX and THREE <= SIX and TWO & THREE == {Fraction(0)}
assert all((a + b) % 1 in THREE for a in THREE for b in THREE)

R = 1.0
SECOND = "series2"


def at(t, r=R):
    a = radians(90 - 360 * float(t))
    return (r * cos(a), r * sin(a))


def name(t):
    if t == 0:
        return "0"
    return rf"\tfrac{{{t.numerator}}}{{{t.denominator}}}"


ALT = ("A circle for the group Q/Z, with six marked points at 0, 1/6, 1/3, 1/2, 2/3 and 5/6, going clockwise from 0 at "
       "the top. A triangle in a first colour joins 0, 1/3 and 2/3, the subgroup Br(K_3/K). A vertical "
       "diameter in a second colour joins 0 and 1/2, the subgroup Br(K_2/K). The points 1/6 and 5/6 lie only in "
       "Br(K_6/K).")


@figure("t6-lgco-brauer", size=(FULL * 0.7, 2.4), alt=ALT)
def plot(c):
    c.view(-2.3, 2.3, -1.8, 1.45)
    c.circle((0, 0), R, color="muted", width=style.VECTOR)
    tri = [at(t) for t in sorted(THREE)]
    c.polygon(tri, color="series1", width=style.VECTOR)
    c.segment(at(Fraction(0)), at(Fraction(1, 2)), color=SECOND, width=style.VECTOR, dash="dashed")
    for t in sorted(SIX):
        color = "ink" if t == 0 else ("series1" if t in THREE else (SECOND if t in TWO else "ink"))
        c.point(at(t), color=color, r=2.0)
        c.label(at(t, R + 0.22), name(t), pos="center", size="small", color=color, gap=0)
    c.label((1.75, 0.55), r"\operatorname{Br}(K_3/K)", pos="center", size="footnotesize", color="series1", gap=0)
    c.label((-1.75, 0.55), r"\operatorname{Br}(K_2/K)", pos="center", size="footnotesize", color=SECOND, gap=0)
    c.label((0, -1.68), r"\operatorname{Br}(K_6/K) = \tfrac16\mathbb{Z}/\mathbb{Z}", pos="center",
            size="footnotesize", gap=0)
