"""S10, Chapter 6, fig:idv-family. One multiplication fact and its two divisions: (-4) x 3 = -12, so
(-12) / 3 = -4 and (-12) / (-4) = 3."""

from mhb.figlib import FULL, figure

A, B = -4, 3
P = A * B


@figure("s10-idv-family", size=(FULL, 2.0), alt="A triangle with the number -12 at the top corner and the numbers -4 and 3 at the bottom corners. Beside it three facts: -4 times 3 is -12, -12 divided by 3 is -4, and -12 divided by -4 is 3.")
def family(c):
    top, left, right = (1.1, 1.5), (0.0, 0.0), (2.2, 0.0)
    c.polygon([top, left, right], color="muted", width=0.7, fill="white")
    for p, v in [(top, P), (left, A), (right, B)]:
        c.circle(p, 0.3, fill="white", color="accent", width=1.0)
        c.label(p, str(v), pos="center", size="small")
    assert P == -12 and P // B == A and P // A == B
    facts = [r"(-4) \times 3 = -12", r"(-12) \div 3 = -4", r"(-12) \div (-4) = 3"]
    for k, f in enumerate(facts):
        c.label((3.0, 1.2 - k * 0.55), f, pos="right", size="small")
