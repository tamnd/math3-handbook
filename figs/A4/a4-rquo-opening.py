"""A4, Chapter 2, fig:rquo-opening. The Gaussian integers coloured by their classes modulo 2 + i.

The ring Z[i] modulo the ideal (2 + i) has five classes. Since i = -2 modulo 2 + i, the class of a + bi is the class of
a - 2b modulo 5. The program colours the points a + bi with |a|, |b| <= 3 by that number, checks that the multiples of
2 + i are exactly the points of class 0, and checks that the square with corners 0, 2 + i, 1 + 3i and -1 + 2i meets each
class once (its area is the norm 5).
"""

from mhb.figlib import FULL, figure

R = 3
POINTS = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]


def cls(a, b):
    return (a - 2 * b) % 5


# the multiples (x + yi)(2 + i) = (2x - y) + (x + 2y)i
MULT = {(2 * x - y, x + 2 * y) for x in range(-9, 10) for y in range(-9, 10)}
assert {p for p in POINTS if cls(*p) == 0} == {p for p in POINTS if p in MULT}
# the half-open square spanned by 2 + i and -1 + 2i holds one point of each class
HALF = [(a, b) for a in range(-3, 4) for b in range(0, 4)
        if 0 <= (2 * a + b) / 5 < 1 and 0 <= (-a + 2 * b) / 5 < 1]
assert sorted(cls(*p) for p in HALF) == [0, 1, 2, 3, 4]

COLOR = ["ink", "series1", "series2", "series3", "series5"]
SQUARE = [(0, 0), (2, 1), (1, 3), (-1, 2)]

ALT = ("A seven by seven grid of the Gaussian integers a + b i with a and b from minus 3 to 3. Each point is coloured "
       "by its class modulo 2 + i, in five colours: black for the multiples of 2 + i, then blue, orange, teal and red. "
       "The black points form a tilted square lattice. A dashed tilted square with corners 0, 2 + i, 1 + 3i and "
       "minus 1 + 2i holds one point of each colour. A key on the right names the five classes.")


@figure("a4-rquo-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    for k in range(-R, R + 1):
        c.segment((k, -R - 0.4), (k, R + 0.4), color="light", width=0.4)
        c.segment((-R - 0.4, k), (R + 0.4, k), color="light", width=0.4)
    c.polygon(SQUARE, color="muted", width=0.7, dash="dashed")
    for a, b in POINTS:
        k = cls(a, b)
        c.point((a, b), color=COLOR[k], r=3.2 if k == 0 else 2.4)
    c.label((0, 0), "0", pos="below left", size="scriptsize")
    c.label((2, 1), "2+i", pos="below right", size="scriptsize")
    c.label((-1, 2), "-1+2i", pos="above left", size="scriptsize")
    c.label((R + 0.5, 0), r"\mathrm{Re}", pos="right", size="scriptsize", color="muted")
    c.label((0, R + 0.5), r"\mathrm{Im}", pos="above", size="scriptsize", color="muted")
    names = [r"(2+i)", r"1+(2+i)", r"2+(2+i)", r"3+(2+i)", r"4+(2+i)"]
    for k in range(5):
        y = 2.2 - 1.1 * k
        c.point((5.3, y), color=COLOR[k], r=3.2 if k == 0 else 2.4)
        c.label((5.3, y), names[k], pos="right", size="footnotesize", gap=6)
