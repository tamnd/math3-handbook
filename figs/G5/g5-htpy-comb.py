"""G5, Chapter 1, fig:htpy-comb. The comb space and the open band y > 1/2.

The comb space is the base [0, 1] x {0} with the teeth {x} x [0, 1] for x = 0 and x = 1/n, n = 1, ..., 12 (the
figure stops at n = 12). The shaded band is the set U of points with y > 1/2. The points x_n = (1/n, 1) are marked and
come close to (0, 1). The program checks that the teeth are 13 segments, that the tops x_n tend to (0, 1) (the
distance at n = 12 is 1/12), and that the teeth have distinct x coordinates. In U the top of each tooth at x = 1/n
is open and closed, while the top of the tooth at x = 0 is closed but not open.
"""

from mhb.figlib import WIDE, figure

NMAX = 12
TEETH = [0.0] + [1 / n for n in range(1, NMAX + 1)]
assert len(TEETH) == 13
assert abs(TEETH[-1] - 1 / 12) < 1e-12
GAPS = sorted(TEETH)
assert min(b - a for a, b in zip(GAPS, GAPS[1:])) > 0

ALT = ("A comb: a horizontal base with vertical teeth at x = 0 and at x = 1/n for n from 1 to 12, crowding toward "
       "the left. The upper half of the picture is shaded. Dots mark the tops of the teeth and the top of the tooth "
       "at x = 0.")


@figure("g5-htpy-comb", size=(WIDE * 0.75, 2.6), alt=ALT)
def plot(c):
    c.region([(-0.06, 0.5), (1.06, 0.5), (1.06, 1.08), (-0.06, 1.08)], color="accent")
    c.segment((-0.06, 0.5), (1.06, 0.5), color="muted", width=0.4, dash="dashed")
    c.segment((0, 0), (1, 0), color="ink", width=1.0)
    for x in TEETH:
        c.segment((x, 0), (x, 1), color="accent" if x == 0 else "ink", width=1.0 if x == 0 else 0.7)
    for n in range(1, NMAX + 1):
        c.point((1 / n, 1), r=1.2)
    c.point((0, 1), r=1.6, color="accent")
    c.label((0, 1), "(0, 1)", pos="above left", size="footnotesize")
    for n in (1, 2, 3):
        c.label((1 / n, 1), f"x_{n}", pos="above", size="footnotesize")
    c.label((0, 0), "(0, 0)", pos="below", size="footnotesize")
    c.label((1.06, 0.8), "U", pos="right")
