"""C21, Chapter 3, fig:nfix-opening. The Nash map of matching pennies.

The row player wins 1 when the coins match and loses 1 when they differ; p and q are the probabilities of heads of
the row and the column player. The program computes the Nash map phi(p, q) = (p', q') of @eq:nfix-nash-map from the
payoff matrix, checks the closed forms of the text for p', checks on a fine grid that (1/2, 1/2) is the only fixed
point, and checks that every arrow of the figure turns clockwise around (1/2, 1/2): the cross product of the vector
from the center to the point and the vector from the point to its image is negative.
"""

from fractions import Fraction as F

from mhb.figlib import figure

A = [[1, -1], [-1, 1]]  # the payoffs of the row player; the column player gets -A


def nash_map(p, q):
    """The image (p', q') of the profile (p, q) under the Nash map."""
    x, y = (p, 1 - p), (q, 1 - q)
    u1 = [A[i][0] * y[0] + A[i][1] * y[1] for i in range(2)]
    u2 = [-(A[0][j] * x[0] + A[1][j] * x[1]) for j in range(2)]
    v1 = x[0] * u1[0] + x[1] * u1[1]
    v2 = y[0] * u2[0] + y[1] * u2[1]
    g1 = [max(0, u - v1) for u in u1]
    g2 = [max(0, u - v2) for u in u2]
    return (x[0] + g1[0]) / (1 + sum(g1)), (y[0] + g2[0]) / (1 + sum(g2))


N = 40
for a in range(N + 1):
    for b in range(N + 1):
        p, q = F(a, N), F(b, N)
        pp, qq = nash_map(p, q)
        if q > F(1, 2):
            g = 2 * (1 - p) * (2 * q - 1)
            assert pp == (p + g) / (1 + g)
        if q < F(1, 2):
            assert pp == p / (1 + 2 * p * (1 - 2 * q))
        assert ((pp, qq) == (p, q)) == ((p, q) == (F(1, 2), F(1, 2)))

GRID = [F(2 * a + 1, 20) for a in range(10)]  # 0.05, 0.15, ..., 0.95
ARROWS = []
for p in GRID:
    for q in GRID:
        pp, qq = nash_map(p, q)
        dx, dy = (pp - p) / 2, (qq - q) / 2
        assert (p - F(1, 2)) * dy - (q - F(1, 2)) * dx < 0
        ARROWS.append(((float(p), float(q)), (float(p + dx), float(q + dy))))

ALT = ("The unit square with p on the horizontal axis and q on the vertical axis. A grid of short arrows shows the "
       "Nash map of matching pennies: each arrow points from a profile toward its image. The arrows turn clockwise "
       "around the point (1/2, 1/2), which is marked in accent and is the only fixed point.")


@figure("c21-nfix-opening", size=(2.9, 2.9), alt=ALT)
def opening(p):
    p.view(-0.12, 1.2, -0.12, 1.2)
    p.axes(0, 1, 0, 1, xlabel="p", ylabel="q", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1],
           xticklabels=["0", r"\frac12", "1"], yticklabels=["0", r"\frac12", "1"], over=0.12)
    p.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
    for a, b in ARROWS:
        if (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 > 0.012 ** 2:
            p.arrow(a, b, color="ink", width=0.6)
    p.point((0.5, 0.5), color="accent", r=2.2)
