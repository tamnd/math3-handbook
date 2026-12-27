"""T1, Chapter 4, fig:rcp-opening. The lattice points of the rectangle for p = 7 and q = 11.

The points (x, y) with 1 <= x <= 3 and 1 <= y <= 5 are split by the diagonal y = 11x/7, which passes through none of
them. Below it lie sum floor(11k/7) = 1 + 3 + 4 = 8 points, above it sum floor(7l/11) = 0 + 1 + 1 + 2 + 3 = 7. The total
15 is odd, so (7/11) and (11/7) differ. The program checks the counts and the symbols.
"""

from mhb.figlib import figure

P, Q = 7, 11
H, K = (P - 1) // 2, (Q - 1) // 2
BELOW = [(x, y) for x in range(1, H + 1) for y in range(1, K + 1) if P * y < Q * x]
ABOVE = [(x, y) for x in range(1, H + 1) for y in range(1, K + 1) if P * y > Q * x]
assert len(BELOW) == 8 and len(ABOVE) == 7 and len(BELOW) + len(ABOVE) == H * K


def leg(a, p):
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


assert leg(Q, P) == 1 and leg(P, Q) == -1

ALT = ("A rectangle of lattice points with x from 1 to 3 and y from 1 to 5. A line from the origin with slope 11/7 "
       "crosses the rectangle and leaves it at the top right corner. Eight points below the line are filled blue, "
       "seven points above it are hollow orange.")


@figure("t1-rcp-opening", size=(1.9, 2.9), alt=ALT)
def rect(c):
    s = 0.45
    c.segment((0, 0), (H * s + 0.35, 0), color="muted", width=0.4)
    c.segment((0, 0), (0, K * s + 0.35), color="muted", width=0.4)
    c.polygon([(0.5 * s, 0.5 * s), (3.5 * s, 0.5 * s), (3.5 * s, 5.5 * s), (0.5 * s, 5.5 * s)], color="light",
              width=0.5)
    c.segment((0, 0), (3.5 * s, 3.5 * s * Q / P), color="ink", width=0.8)
    for x, y in BELOW:
        c.point((x * s, y * s), color="series1", r=2.2)
    for x, y in ABOVE:
        c.point((x * s, y * s), color="series2", r=2.2, hollow=True)
    for x in range(1, H + 1):
        c.label((x * s, 0), str(x), pos="below", size="scriptsize", color="muted")
    for y in range(1, K + 1):
        c.label((0, y * s), str(y), pos="left", size="scriptsize", color="muted")
    c.label((3.5 * s, 5.5 * s), r"y = \tfrac{11}{7}x", pos="right", size="scriptsize")
