"""A7, Chapter 4, fig:pdec-opening. The zero set of (x^2, xy), the line x = 0, with a fat point at the origin.

A polynomial f lies in (x^2, xy) exactly when f vanishes on the line x = 0 and its derivative in the x direction
vanishes at the origin. The program checks this on the monomials x^a y^b of degree at most 6: x^a y^b lies in
(x^2, xy) exactly when a >= 1 and (a, b) is not (1, 0), the one monomial with a nonzero x derivative at 0.
"""

from mhb.figlib import WIDE, figure, tint

GENS = [(2, 0), (1, 1)]
MONS = [(a, b) for a in range(7) for b in range(7) if a + b <= 6]


def in_ideal(a, b):
    return any(a >= g and b >= h for g, h in GENS)


def on_line(a, b):
    """x^a y^b vanishes on the line x = 0."""
    return a >= 1


def dx_at_0(a, b):
    """The x derivative of x^a y^b at the origin."""
    return 1 if (a, b) == (1, 0) else 0


assert all(in_ideal(a, b) == (on_line(a, b) and dx_at_0(a, b) == 0) for a, b in MONS)
assert in_ideal(2, 0) and in_ideal(1, 1) and not in_ideal(1, 0) and not in_ideal(0, 1)

ALT = ("The x and y axes. The vertical axis x = 0 is drawn thick as the zero set. At the origin sits a dot with a "
       "short double arrow along the horizontal axis, labeled (x^2, y), the direction in which the derivative must "
       "vanish.")

COL = "accent"
R = 1.1


@figure("a7-pdec-opening", size=(WIDE * 0.6, 2.2), alt=ALT)
def opening(c):
    c.segment((-R, 0), (R, 0), color="muted", width=0.4)
    c.label((R, 0), "x", pos="right", size="footnotesize", color="muted")
    c.curve([(0, -R), (0, R)], color=COL)
    c.label((0, R), "x = 0", pos="above", size="footnotesize")
    c.arrow((-0.45, 0), (0.45, 0), color=tint(COL, 0.4), width=0.8, both=True)
    c.point((0, 0), color=COL, r=2.0)
    c.label((0.45, 0), "(x^2, y)", pos="above right", size="footnotesize")
