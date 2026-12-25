"""A7, Chapter 12, fig:flt-torsion. Two modules over k[t] with torsion at t = 0.

Left: k[t]/(t), whose fibre over t = c is k[t]/(t, t - c). Right: k[x, t]/(xt), whose fibre over t = c is k[x]/(cx). The
program counts the points of the fibres over F_13, and checks that the class of x is not zero while t x is.
"""

from mhb.figlib import WIDE, figure

Q = 13
POINT = {c: [t for t in range(Q) if t == 0 and t == c] for c in range(Q)}
assert POINT[0] == [0] and all(POINT[c] == [] for c in range(1, Q))
LINES = {c: [x for x in range(Q) if c * x % Q == 0] for c in range(Q)}
assert LINES[0] == list(range(Q)) and all(LINES[c] == [0] for c in range(1, Q))


def in_xt(monomial):
    """Is the monomial x^i t^j in the ideal (xt)?"""
    return monomial[0] >= 1 and monomial[1] >= 1


assert not in_xt((1, 0)) and in_xt((1, 1))   # x is not 0 in the quotient, and t x is

ALT = ("Two panels, each over a horizontal t-line with a tick at t = 0. Left: a single dot stands over t = 0 and nothing else. Right: "
       "a thin horizontal line x = 0 runs over the whole t-line, and a thick vertical line stands over t = 0.")

R, BASE = 1.5, -1.6


def base(c, name):
    c.view(-R - 0.45, R + 1.05, BASE - 1.0, 1.75)
    c.arrow((-R - 0.2, BASE), (R + 0.3, BASE), color="muted")
    c.label((R + 0.3, BASE), "t", pos="right", size="footnotesize")
    c.tick((0, BASE), color="muted")
    c.label((0, BASE - 0.05), "0", pos="below", size="footnotesize")
    c.label((0, BASE - 0.75), name, pos="center", size="footnotesize")


@figure("a7-flt-torsion", size=(WIDE * 0.8, 2.6), panels=2, alt=ALT)
def torsion(left, right):
    base(left, "k[t]/(t)")
    left.point((0, 0), color="accent", r=2.6)
    base(right, "k[x, t]/(xt)")
    right.segment((-R - 0.2, 0), (R + 0.2, 0), color="ink", width=0.8)
    right.segment((0, -1.15), (0, 1.15), color="accent", width=2.2)
    right.label((R + 0.2, 0), "x = 0", pos="right", size="footnotesize")
    right.label((0, 1.15), r"t \cdot x = 0", pos="above", size="footnotesize", color="accent")
