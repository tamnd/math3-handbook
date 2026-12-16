"""F3, Chapter 10, fig:cum-opening. The universe V as the letter V.

The ordinals run up the axis. The stage V_alpha is the part of the V below the level alpha, shaded in colour; the
levels omega and omega + 1 are marked below it.
"""

from mhb.figlib import FULL, figure, tint

TOP = 5.0
SLOPE = 0.6
LEVELS = [(1.4, r"V_\omega"), (2.0, r"V_{\omega + 1}"), (3.4, r"V_\alpha")]
assert all(0 < y < TOP for y, _ in LEVELS) and [y for y, _ in LEVELS] == sorted(y for y, _ in LEVELS)


def half(y):
    return SLOPE * y


ALT = ("A large letter V whose point is at the bottom. A vertical axis labelled Ord runs up its middle. Horizontal "
       "levels cut the V at the heights omega, omega + 1 and alpha, labelled V_omega, V_omega+1 and V_alpha. The part "
       "of the V below the level alpha is shaded in colour.")


@figure("f3-cum-opening", size=(FULL * 0.6, 2.8), alt=ALT)
def opening(c):
    ya = LEVELS[-1][0]
    c.polygon([(0, 0), (half(ya), ya), (-half(ya), ya)], fill=tint("accent", 0.8), color=None)
    c.segment((0, 0), (-half(TOP), TOP), color="ink", width=0.8)
    c.segment((0, 0), (half(TOP), TOP), color="ink", width=0.8)
    c.arrow((0, 0), (0, TOP + 0.4), color="muted", width=0.5)
    c.label((0, TOP + 0.4), r"\mathrm{Ord}", pos="above", size="footnotesize")
    c.label((half(TOP), TOP), "V", pos="right")
    for y, name in LEVELS:
        col = "accent" if y == ya else "ink"
        c.segment((-half(y), y), (half(y), y), color=col, width=0.6 if y == ya else 0.4, dash=None if y == ya else "dashed")
        c.label((half(y) + 0.1, y), name, pos="right", size="footnotesize", color=col)
    c.label((0, 0), r"\emptyset", pos="below", size="footnotesize")
