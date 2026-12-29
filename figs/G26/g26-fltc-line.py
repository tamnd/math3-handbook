"""G26, Chapter 4, fig:fltc-line. A line shelling of a pentagon.

The pentagon has the corners (0, 0), (4, 0), (5, 3), (2, 5), (-1, 3), and E_k joins corner k to corner k + 1. The
point z = (3/4, 15/4) is inside. In the normal form at z each edge E has a row <a, x - z> <= 1, and t(E) = <a, c>
for c = (4, 3). The program finds these numbers in exact arithmetic and checks the values of the text: 68/25, 4/5,
2/3, -4/5, -5/2 for E_3, E_4, E_2, E_1, E_5. The flight z + s c meets the line of E at s = 1/t(E). The shelling
order is the order by decreasing t, and the program checks that each edge meets the earlier ones in one corner, and
the last one in two.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

C = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)]
Z = (Fr(3, 4), Fr(15, 4))
DIR = (4, 3)


def row(k):
    """The row <a, x - z> <= 1 of the edge E_{k+1} in the normal form at z."""
    (x0, y0), (x1, y1) = C[k], C[(k + 1) % 5]
    n = (y1 - y0, x0 - x1)  # outward, since the corners go around counterclockwise
    b = n[0] * x0 + n[1] * y0
    gap = b - (n[0] * Z[0] + n[1] * Z[1])
    assert gap > 0  # z is inside
    return (Fr(n[0]) / gap, Fr(n[1]) / gap)


A = [row(k) for k in range(5)]
T = [a[0] * DIR[0] + a[1] * DIR[1] for a in A]
assert T == [Fr(-4, 5), Fr(2, 3), Fr(68, 25), Fr(4, 5), Fr(-5, 2)]
ORDER = sorted(range(5), key=lambda k: -T[k])
assert ORDER == [2, 3, 1, 0, 4]  # E_3, E_4, E_2, E_1, E_5

done = set()
for j, k in enumerate(ORDER):
    ends = {k, (k + 1) % 5}  # the corners of E_{k+1}
    shared = sum(1 for e in ends if any(e in {i, (i + 1) % 5} for i in done))
    assert shared == (0 if j == 0 else 2 if j == 4 else 1)
    done.add(k)

HITS = [(float(Z[0] + DIR[0] / T[k]), float(Z[1] + DIR[1] / T[k])) for k in ORDER]
assert abs(HITS[0][0] - (3 / 4 + 4 * 25 / 68)) < 1e-12 and HITS[3] == (-4.25, 0.0)

ALT = ("A shaded pentagon with the corners (0, 0), (4, 0), (5, 3), (2, 5) and (-1, 3). The lines of its five edges "
       "are drawn thin and long. A thick line runs from the lower left to the upper right through the inside point "
       "z, with an arrow c to the upper right. Five dots on this line are numbered: 1 where it leaves the pentagon "
       "through the top right edge, 2 and 3 farther up on the lines of the upper left edge and the right edge, 4 far "
       "down on the line of the bottom edge, and 5 where it enters through the lower left edge.")


@figure("g26-fltc-line", size=(4.6, 3.3), alt=ALT)
def line(c):
    c.view(-5.2, 8.2, -1.6, 9.2)
    c.region(C, color="accent", edge="ink")
    for k in range(5):
        c.line(C[k], C[(k + 1) % 5], color="muted", width=0.4)
    z = (float(Z[0]), float(Z[1]))
    c.line(z, (z[0] + 4, z[1] + 3), color="ink", width=0.9)
    c.arrow(z, (z[0] + 0.72, z[1] + 0.54), color="accent", width=1.4, label="c", pos="below right")
    c.point(z, "z", pos="below right")
    for j, p in enumerate(HITS):
        c.point(p, str(j + 1), pos=("below", "above left", "above left", "below right", 165)[j], halo=True)
