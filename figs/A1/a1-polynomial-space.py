"""A1, Chapter 4, fig:polynomial-space. Sums and multiples of polynomials of degree at most 2.

(a) p(x) = 1 + x - x^2, q(x) = x^2 - 2 and p + q = x - 1: the sum of two polynomials of degree 2 can have degree 1.
(b) The multiples c p for c = 2, 1, 1/2 and -1. The method: the program adds the lists of coefficients and checks
the sum at three points.
"""

from mhb.figlib import FULL, figure, style

P = (1, 1, -1)     # coefficients of 1, x, x^2
Qc = (-2, 0, 1)
S = tuple(a + b for a, b in zip(P, Qc))
assert S == (-1, 1, 0)


def ev(c, x):
    return c[0] + c[1] * x + c[2] * x * x


assert all(ev(S, x) == ev(P, x) + ev(Qc, x) for x in (-1, 0, 2))


ALT = ("Left: two parabolas and the line that is their sum. "
       "Right: a parabola and its multiples by 2, one half and minus one.")


@figure("a1-polynomial-space", size=(FULL, 2.2), panels=2, alt=ALT)
def polys(a, b):
    for c in (a, b):
        c.view(-2.0, 2.6, -3.6, 3.6)
        c.segment((-2.0, 0), (2.6, 0), color="muted", width=style.AXIS)
        c.segment((0, -3.6), (0, 3.6), color="muted", width=style.AXIS)
    a.function(lambda x: ev(P, x), -1.9, 2.5, color="ink", width=style.VECTOR, ymax=3.6)
    a.function(lambda x: ev(Qc, x), -1.9, 2.5, color="ink", width=style.VECTOR, dash="dashed", ymax=3.6)
    a.function(lambda x: ev(S, x), -1.9, 2.5, ymax=3.6)
    a.label((-1.6, ev(P, -1.6)), "p", pos="right")
    a.label((-1.9, ev(Qc, -1.9)), "q", pos="left")
    a.label((2.2, ev(S, 2.2)), "p + q", pos="below right", color="accent")
    a.caption = "a sum"
    for k, dash in ((2, "solid"), (1, "solid"), (0.5, "dashed"), (-1, "dashed")):
        cp = tuple(k * t for t in P)
        accent = k == 1
        b.function(lambda x, cp=cp: ev(cp, x), -1.9, 2.5, color="accent" if accent else "ink",
                   width=style.CURVE if accent else style.VECTOR, dash=dash, ymax=3.6)
    b.label((0.5, ev(P, 0.5)), "p", pos="above", color="accent")
    b.label((0.5, 2 * ev(P, 0.5)), "2p", pos="above")
    b.label((2.1, 0.5 * ev(P, 2.1)), "p/2", pos="right")
    b.label((1.0, -ev(P, 1.0)), "-p", pos="below")
    b.caption = "multiples"
