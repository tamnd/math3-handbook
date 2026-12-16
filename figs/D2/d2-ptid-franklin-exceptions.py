"""D2, Chapter 5, fig:ptid-franklin-exceptions. The two partitions with three parts where Franklin's moves fail.

They are 5 + 4 + 3 of 12 = 3 (3 * 3 - 1)/2 and 6 + 5 + 4 of 15 = 3 (3 * 3 + 1)/2. In both the slope runs through all
r = 3 rows and meets the base in its last cell. The method: the program builds (2j - 1) + ... + j and 2j + ... + (j + 1)
for j = 3, checks their sizes, and checks that the base s and the slope t satisfy s = t = r and s = t + 1, t = r.
"""

from mhb.figlib import FULL, figure, style, tint

J = 3
A = [2 * J - 1 - i for i in range(J)]
B = [2 * J - i for i in range(J)]
assert A == [5, 4, 3] and B == [6, 5, 4]
assert sum(A) == J * (3 * J - 1) // 2 == 12 and sum(B) == J * (3 * J + 1) // 2 == 15


def base_slope(lam):
    t = 1
    while t < len(lam) and lam[t] == lam[t - 1] - 1:
        t += 1
    return lam[-1], t


assert base_slope(A) == (3, 3) and base_slope(B) == (4, 3)

ALT = ("Two Ferrers diagrams. Left: rows of 5, 4 and 3 squares, of 12 in all; the bottom row of 3 is filled as the "
       "base and a line through the last squares of the three rows marks the slope of 3, which shares its last "
       "square with the base. Right: rows of 6, 5 and 4, of 15 in all, with the base of 4 filled and the slope of 3 "
       "marked in the same way.")


def diagram(c, ox, lam):
    r = len(lam)
    for i, a in enumerate(lam):
        for j in range(a):
            fill = tint("series1", 0.4) if i == r - 1 else "white"
            c.polygon([(ox + j, -i), (ox + j + 1, -i), (ox + j + 1, -i - 1), (ox + j, -i - 1)], fill=fill,
                      color="ink", width=style.CTRL)
    c.polyline([(ox + lam[0] - 0.5, -0.5), (ox + lam[-1] - 0.5, -r + 0.5)], color="series2",
               width=2.2 * style.VECTOR)
    c.point((ox + lam[0] - 0.5, -0.5), color="series2", r=1.6)
    c.point((ox + lam[-1] - 0.5, -r + 0.5), color="series2", r=1.6)


@figure("d2-ptid-franklin-exceptions", size=(FULL, 1.3), alt=ALT)
def exceptions(c):
    diagram(c, 0, A)
    c.label((2.5, -3.6), r"5 + 4 + 3 = 12,\ s = t = r = 3", pos="center", size="footnotesize")
    diagram(c, 10, B)
    c.label((13, -3.6), r"6 + 5 + 4 = 15,\ s = t + 1 = 4", pos="center", size="footnotesize")
