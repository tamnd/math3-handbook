"""D2, Chapter 5, fig:ptid-franklin. Franklin's involution on 7 + 6 + 5 + 3 and on its image 8 + 7 + 6.

The base is the smallest part, filled; the slope is the run of the last cells of the top rows whose lengths go down by
one, marked by a line. The method: the program computes the base s and the slope t of both partitions, checks
s = 3 <= t = 3 on the left and s = 6 > t = 3 on the right, applies the moves, and checks that each takes one partition
of 21 to the other.
"""

from mhb.figlib import FULL, figure, style, tint


def base_slope(lam):
    t = 1
    while t < len(lam) and lam[t] == lam[t - 1] - 1:
        t += 1
    return lam[-1], t


def franklin(lam):
    s, t, r = *base_slope(lam), len(lam)
    if s <= t and not (s == t == r):
        mu = lam[:-1]
        return [a + 1 if i < s else a for i, a in enumerate(mu)]
    if s > t and not (t == r and s == t + 1):
        return [a - 1 if i < t else a for i, a in enumerate(lam)] + [t]
    return lam


LEFT, RIGHT = [7, 6, 5, 3], [8, 7, 6]
assert base_slope(LEFT) == (3, 3) and base_slope(RIGHT) == (6, 3)
assert franklin(LEFT) == RIGHT and franklin(RIGHT) == LEFT and sum(LEFT) == 21

ALT = ("Two Ferrers diagrams with arrows between them. Left: rows of 7, 6, 5 and 3 squares; the bottom row of 3 is "
       "filled as the base, and a line through the last squares of the top three rows marks the slope. Right: rows of "
       "8, 7 and 6; the last squares of the three rows are filled, they came from the old base and form the new "
       "slope, and the bottom row of 6 is the new base.")


def diagram(c, ox, lam, filled):
    for i, a in enumerate(lam):
        for j in range(a):
            fill = tint("series1", 0.4) if (i, j) in filled else "white"
            c.polygon([(ox + j, -i), (ox + j + 1, -i), (ox + j + 1, -i - 1), (ox + j, -i - 1)], fill=fill,
                      color="ink", width=style.CTRL)
    s, t = base_slope(lam)
    c.polyline([(ox + lam[0] - 0.5, -0.5), (ox + lam[t - 1] - 0.5, -t + 0.5)], color="series2",
               width=2.2 * style.VECTOR)
    c.point((ox + lam[0] - 0.5, -0.5), color="series2", r=1.6)
    c.point((ox + lam[t - 1] - 0.5, -t + 0.5), color="series2", r=1.6)


@figure("d2-ptid-franklin", size=(FULL, 1.9), alt=ALT)
def franklin_fig(c):
    diagram(c, 0, LEFT, {(3, j) for j in range(3)})
    c.label((3.5, -4.6), r"s = 3 \le t = 3", pos="center", size="footnotesize")
    c.arrow((8, -1.2), (11, -1.2), color="ink")
    c.arrow((11, -2.4), (8, -2.4), color="ink")
    c.label((9.5, -1.2), r"\text{base up}", pos="above", size="footnotesize")
    c.label((9.5, -2.4), r"\text{slope down}", pos="below", size="footnotesize")
    diagram(c, 12, RIGHT, {(i, RIGHT[i] - 1) for i in range(3)})
    c.label((16, -4.6), r"s = 6 > t = 3", pos="center", size="footnotesize")
