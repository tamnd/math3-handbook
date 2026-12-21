"""T4, Chapter 11, fig:cnum-twist.

The number of points of E_n : y^2 = x^3 - n^2 x over F_13, the point at infinity included, for n = 1, ..., 12.
Since 13 = 1 mod 4, the curve E_1 has trace a_13 = 6 and 8 points, and E_n is E_1 twisted by the sign (n/13): the
six squares n = 1, 3, 4, 9, 10, 12 modulo 13 give 8 points and the six non-squares give 20 = 14 + 6.

The method: the program counts the points by running over all x in F_13 and checks the formula
#E_n(F_13) = 14 - (n/13) a_13(E_1).
"""

from mhb.figlib import FULL, figure

P = 13


def points(n):
    sq = [0] * P
    for y in range(P):
        sq[y * y % P] += 1
    return 1 + sum(sq[(x ** 3 - n * n * x) % P] for x in range(P))


SQUARES = sorted({k * k % P for k in range(1, P)})
COUNT = {n: points(n) for n in range(1, P)}
A13 = P + 1 - COUNT[1]
assert SQUARES == [1, 3, 4, 9, 10, 12] and A13 == 6
assert all(COUNT[n] == P + 1 - (1 if n in SQUARES else -1) * A13 for n in COUNT)
assert {COUNT[n] for n in SQUARES} == {8} and {COUNT[n] for n in COUNT if n not in SQUARES} == {20}

ALT = ("A bar chart of the number of points of E_n over F_13 for n = 1 to 12. The bars for n = 1, 3, 4, 9, 10 and "
       "12, the squares modulo 13, have height 8. The bars for n = 2, 5, 6, 7, 8 and 11 have height 20. A dashed "
       "horizontal line at 14 = 13 + 1 lies 6 above the short bars and 6 below the tall ones.")


@figure("t4-cnum-twist", size=(4.6, 2.3), aspect="auto", alt=ALT)
def twist(c):
    c.view(-1.6, 14.6, -3.6, 23.5)
    c.axes(0, 13.4, 0, 22.0, xlabel="n", ylabel="", xticks=(), yticks=(8, 14, 20), zero="", over=0.4)
    for n, k in COUNT.items():
        col = "series1" if n in SQUARES else "series2"
        c.polygon([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, k), (n - 0.3, k)], fill=col, color=col, width=0.4)
        c.label((n, 0), str(n), pos="below", size="footnotesize")
    c.segment((0, P + 1), (13.4, P + 1), color="ink", width=0.6, dash="dashed")
    c.label((13.4, P + 1), "p + 1", pos="right", size="footnotesize")
