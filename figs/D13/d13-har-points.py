"""D13, Chapter 12, fig:har-points. The 49 points of F_7^2, with x to the right and y upward, and the lines x = 0,
y = 0 and x + y = 1 of case 1 of Section 12.1, reduced modulo 7. The points on a line are hollow, the others filled.
Checked below: the lines have 7 points each, any two meet in exactly one point, no point is on all three, and
31 = 7^2 - 3 * 7 + 3 points lie on no line, the value of chi(t) = t^2 - 3t + 3 at t = 7."""

from mhb.figlib import figure

p = 7
LINES = [(1, 0, 0), (0, 1, 0), (1, 1, 1)]          # u x + v y = w modulo 7


def on(line, x, y):
    u, v, w = line
    return (u * x + v * y - w) % p == 0


PTS = [(x, y) for x in range(p) for y in range(p)]
for i, l in enumerate(LINES):
    assert sum(on(l, *q) for q in PTS) == p
    for m in LINES[i + 1:]:
        assert sum(on(l, *q) and on(m, *q) for q in PTS) == 1
assert not any(all(on(l, *q) for l in LINES) for q in PTS)
FREE = [q for q in PTS if not any(on(l, *q) for l in LINES)]
assert len(FREE) == 31 == p ** 2 - 3 * p + 3

S = 0.4

ALT = ("A square grid of 7 by 7 points, the columns x = 0 to 6 from left to right and the rows y = 0 to 6 from bottom "
       "to top. The points of the left column, of the bottom row and the seven points with x + y = 1 modulo 7, that "
       "is (0, 1), (1, 0), (2, 6), (3, 5), (4, 4), (5, 3) and (6, 2), are hollow. The other 31 points are filled.")


@figure("d13-har-points", size=(2.6, 2.6), aspect="equal", alt=ALT)
def points(c):
    for (x, y) in PTS:
        hollow = (x, y) not in FREE
        c.point((x * S, y * S), hollow=hollow, r=2.0 if hollow else 1.7)
    for k in range(p):
        c.label((k * S, -0.42), str(k), pos="center", size="footnotesize")
        c.label((-0.42, k * S), str(k), pos="center", size="footnotesize")
    c.label((3 * S, -0.8), "x", pos="center")
    c.label((-0.8, 3 * S), "y", pos="center")
