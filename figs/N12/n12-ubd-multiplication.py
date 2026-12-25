"""N12, Chapter 1, fig:ubd-multiplication. The function g that is x on [0, 1] and 2 on (1, 2], and the spectrum of
M_g on L^2(0, 2).

The spectrum is the essential range [0, 1] together with {2}. The value 2 is an eigenvalue, since g = 2 on a set of
measure 1, and the values in [0, 1] are not eigenvalues, since each is taken at one point only. The program checks
this with the measures of the level sets {g = y} and of the sets {|g - y| < r} on a grid of y.
"""

from mhb.figlib import figure


def level_measure(y):
    """The measure of {x in [0, 2] : g(x) = y}."""
    return 1.0 if y == 2 else 0.0


def near_measure(y, r):
    """The measure of {x in [0, 2] : |g(x) - y| < r}."""
    part1 = max(0.0, min(1.0, y + r) - max(0.0, y - r))
    part2 = 1.0 if abs(2 - y) < r else 0.0
    return part1 + part2


r = 0.02
for i in range(301):
    y = 3 * i / 300
    in_spectrum = -r < y < 1 + r or abs(y - 2) < r
    assert (near_measure(y, r) > 0) == in_spectrum, y
    assert (level_measure(y) > 0) == (y == 2)

ALT = ("Axes from 0 to 2 across and 0 to 2.3 up. The graph of g rises along the diagonal from (0, 0) to (1, 1), "
       "jumps, and runs flat at height 2 from 1 to 2. On the vertical axis a thick bar covers [0, 1], the approximate "
       "eigenvalues, and a large dot at 2 marks the eigenvalue 2.")


@figure("n12-ubd-multiplication", size=(3.4, 2.4), aspect="auto", alt=ALT)
def multiplication(c):
    c.axes(0, 2.1, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1, 2], over=0.1)
    c.segment((0, 0), (1, 1), color="accent", width=1.0)
    c.segment((1, 2), (2, 2), color="accent", width=1.0)
    c.point((1, 1), color="accent", r=1.4)
    c.point((1, 2), color="accent", hollow=True, r=1.4)
    c.helper((1, 1), (1, 0))
    c.helper((0, 2), (1, 2))
    c.segment((0, 0), (0, 1), color="accent", width=2.6)
    c.point((0, 2), color="accent", r=2.4)
    c.text((0, 0.5), "approximate", pos="left", size="scriptsize", color="accent", gap=5)
    c.text((0, 0.3), "eigenvalues", pos="left", size="scriptsize", color="accent", gap=5)
    c.text((0, 2), "eigenvalue", pos="left", size="scriptsize", color="accent", gap=14)
