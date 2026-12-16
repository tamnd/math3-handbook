"""A4, Chapter 8, fig:modh-quotient. The six classes of Z^2 modulo N = Z(2, 0) + Z(1, 3).

The map phi(a, b) = 3a - b modulo 6 has kernel N, and (a, b) lies in the class of (0, j) with j = b - 3a modulo 6.
Each point of a window of Z^2 carries its j. The points with j = 0, the points of N, are circled. The program checks
that phi(0, j) = -j, so the classes of (0, j) are distinct, and that j = 0 exactly on N.
"""

from mhb.figlib import figure

X0, X1, Y0, Y1 = 0, 5, 0, 5


def cls(a, b):
    return (b - 3 * a) % 6


def in_n(a, b):
    return b % 3 == 0 and (a - b // 3) % 2 == 0


assert all((3 * 0 - j) % 6 == (-j) % 6 for j in range(6))
assert all((cls(a, b) == 0) == in_n(a, b) for a in range(-6, 7) for b in range(-6, 7))
assert cls(5, 7) == 4

ALT = ("The points of Z^2 with both coordinates from 0 to 5, each replaced by a number from 0 to 5, the index j of "
       "its class. Along the bottom row the numbers read 0, 3, 0, 3, 0, 3, and going up a column each number grows by "
       "1 modulo 6. The points marked 0, such as (0, 0), (2, 0) and (1, 3), are circled.")


@figure("a4-modh-quotient", size=(3.0, 2.9), alt=ALT)
def quotient(c):
    c.axes(X0 - 0.4, X1 + 0.4, Y0 - 0.4, Y1 + 0.4, xlabel="a", ylabel="b", xticks=list(range(X1 + 1)),
           yticks=list(range(Y1 + 1)), origin=(X0 - 0.6, Y0 - 0.6), zero="")
    for a in range(X0, X1 + 1):
        for b in range(Y0, Y1 + 1):
            j = cls(a, b)
            if j == 0:
                c.circle((a, b), 0.3, color="accent", width=0.7, fill=None)
            c.label((a, b), str(j), pos="center", size="footnotesize", gap=0,
                    color="accent" if j == 0 else "ink")
