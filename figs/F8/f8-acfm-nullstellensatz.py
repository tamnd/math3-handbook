"""F8, Chapter 5, fig:acfm-nullstellensatz. The proof of the weak theorem of zeros: K inside K[x]/m inside L.

The program checks the step on a small case over Q with one variable: for the maximal ideal m = (x^2 + 1), the class
xi of x in Q[x]/m, computed as pairs (r, s) for r + s xi, is a zero of x^2 + 1, and each nonzero class has an inverse,
so the quotient is a field.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint


def mul(u, v):                       # (r + s xi)(r' + s' xi) with xi^2 = -1
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


XI = (Q(0), Q(1))
sq = mul(XI, XI)
assert (sq[0] + 1, sq[1]) == (0, 0)
for r in range(-3, 4):
    for s in range(-3, 4):
        if (r, s) != (0, 0):
            n = Q(r * r + s * s)
            assert mul((Q(r), Q(s)), (r / n, -s / n)) == (1, 0)

ALT = ("Three nested boxes: K inside K[x]/m inside L. The point xi, the tuple of the classes of the variables, lies in "
       "the middle box and is a zero of I. A curved arrow goes from L back to K with the words: a common zero exists.")


@figure("f8-acfm-nullstellensatz", size=(FULL * 0.9, 2.1), alt=ALT)
def nullstellensatz(c):
    c.rounded_rect(0, 0, 9.0, 3.0, 0.3, color="ink", width=0.8, fill=tint("accent", 0.94))
    c.rounded_rect(0.4, 0.35, 6.4, 2.65, 0.25, color="accent", width=0.8, fill=tint("accent", 0.84))
    c.rounded_rect(0.8, 0.7, 3.2, 2.3, 0.2, color="accent", width=0.8, fill=tint("accent", 0.7))
    c.label((2.0, 1.5), "K", pos="center")
    c.label((4.8, 2.25), r"K[x] / \mathfrak{m}", pos="center", size="small")
    c.label((8.6, 2.6), "L", pos="center")
    c.point((4.8, 1.25), r"\xi", pos="right", r=2.8, color="accent")
    c.text((4.8, 1.25), "a zero of I", pos="below", size="footnotesize", gap=6)
    c.arrow((7.7, 1.2), (3.3, 0.15), color="accent", width=0.8)
    c.text((7.95, 0.75), "a common zero exists", pos="center", size="footnotesize", halo=True)
