"""G1, Chapter 12, fig:fsp-curry. The exponential law as a triangle of maps.

The top arrow is f: X x Y -> Z. The left arrow goes down from X x Y to C(Y, Z) x Y and is fhat x id_Y, and the right
arrow goes up from C(Y, Z) x Y to Z and is ev. The triangle commutes: ev(fhat(x), y) = f(x, y). The program checks
this on a sample map f(x, y) = x y + y^2 at a few points.
"""

from mhb.figlib import FULL, figure


def f(x, y):
    return x * y + y * y


def fhat(x):
    return lambda y: f(x, y)


def ev(h, y):
    return h(y)


assert all(ev(fhat(x), y) == f(x, y) for x in (-1, 0, 2) for y in (-2, 1, 3))
TL, TR, BM = (0.0, 1.5), (4.0, 1.5), (2.0, 0.0)
ALT = ("A triangle of arrows. The top arrow f goes from X times Y on the left to Z on the right. An arrow labelled "
       "f hat times the identity of Y goes down from X times Y to C(Y, Z) times Y at the bottom, and an arrow "
       "labelled ev goes up from there to Z.")


@figure("g1-fsp-curry", size=(FULL * 0.6, 1.8), aspect="equal", alt=ALT)
def curry(c):
    c.label(TL, r"X \times Y", pos="center", size="small")
    c.label(TR, "Z", pos="center", size="small")
    c.label(BM, r"C(Y, Z) \times Y", pos="center", size="small")
    c.arrow((0.75, 1.5), (3.7, 1.5), color="ink", width=0.8)
    c.label((2.0, 1.5), "f", pos="above", size="scriptsize")
    c.arrow((0.25, 1.25), (1.35, 0.28), color="accent", width=0.8)
    c.label((0.8, 0.76), r"\hat{f} \times \mathrm{id}_Y", pos="left", size="scriptsize", color="accent")
    c.arrow((2.65, 0.28), (3.8, 1.25), color="ink", width=0.8)
    c.label((3.22, 0.76), r"\operatorname{ev}", pos="right", size="scriptsize")
    c.view(-0.9, 4.6, -0.35, 1.85)
