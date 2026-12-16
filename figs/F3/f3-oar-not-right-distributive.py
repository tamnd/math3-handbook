"""F3, Chapter 5, fig:oar-not-right-distributive. (omega + 1) times 2 against omega times 2 + 2.

The first row is two copies of omega + 1, one after the other. The extra point of the first copy is followed by a whole
copy of omega, so it is no longer last: it becomes the first point of the second omega, and the row is omega times 2 + 1.
The second row is two copies of omega and then two points. The program counts the points after the last copy of omega
on each row: one on the first row, two on the second.
"""

from mhb.figlib import FULL, figure

L, R, N = 10.0, 0.72, 11
H = 4.1                     # length of a copy of omega


def omega(a, b, n=N):
    return [a + (b - a) * (1 - R ** k) for k in range(n)]


ROW1 = omega(0, H) + [H] + omega(H + 0.45, 2 * H + 0.45) + [2 * H + 0.45]
ROW2 = omega(0, H) + omega(H, 2 * H) + [2 * H, 2 * H + 0.45]
EXTRA1 = [H, 2 * H + 0.45]
for xs in (ROW1, ROW2):
    assert all(a < b for a, b in zip(xs, xs[1:]))
assert sum(1 for x in ROW1 if x >= 2 * H + 0.45) == 1
assert sum(1 for x in ROW2 if x >= 2 * H) == 2

ALT = ("Two rows of dots. The first row, omega plus 1 times 2, is a copy of omega, a filled extra dot, then a second "
       "copy of omega and a second extra dot. The first extra dot sits at the start of the second copy of omega. The "
       "second row, omega times 2 plus 2, is two copies of omega followed by two dots.")


@figure("f3-oar-not-right-distributive", size=(FULL, 1.1), alt=ALT)
def not_right_distributive(c):
    for i, (name, xs) in enumerate([(r"(\omega + 1) \cdot 2", ROW1), (r"\omega \cdot 2 + 2", ROW2)]):
        y = -1.1 * i
        c.segment((0, y), (2 * H + 0.8, y), color="light")
        c.label((-0.3, y), name, pos="left")
        for x in xs:
            if i == 0 and x in EXTRA1:
                c.point((x, y), r=2.2, color="accent")
            elif x >= 2 * H:
                c.point((x, y), r=1.6)
            else:
                c.point((x, y), r=1.3 if (x % H) < 0.42 * H else 0.8)
    c.label((H, 0), r"\omega", pos="above", size="small", color="accent")
    c.label((2 * H + 0.45, 0), r"\omega \cdot 2", pos="above", size="small", color="accent")
    c.label((2 * H, -1.1), r"\omega \cdot 2", pos="below", size="small")
    c.label((2 * H + 0.45, -1.1), r"\omega \cdot 2 + 1", pos="below right", size="small")
