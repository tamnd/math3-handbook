"""G25, Chapter 2, fig:dsrg-product. The product of A = 2 and B = 3 with the helping point P = (0, 1).

The program draws eq:dsrg-product with parallels and checks Q = (0, 3) and S = (6, 0).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

O, I, A, B, P = (0, 0), (1, 0), (2, 0), (3, 0), (0, 1)


def parallel(p, q, r, axis):
    """The point where the parallel to pq through r meets the line on which the coordinate with this number is 0."""
    v = (q[0] - p[0], q[1] - p[1])
    k = F(-r[axis], v[axis])
    return (r[0] + k * v[0], r[1] + k * v[1])


Q = parallel(I, P, B, 0)
S = parallel(P, A, Q, 1)
assert Q == (0, 3) and S == (6, 0)

ALT = ("A horizontal line m with the points O, I, A, B and S at 0, 1, 2, 3 and 6, and a vertical line through O with P at 1 "
       "and Q at 3. The segments IP and BQ are parallel, and the segments PA and QS are parallel.")


@figure("g25-dsrg-product", size=(FULL * 0.8, 2.3), alt=ALT)
def plot(a):
    a.segment((-0.7, 0), (6.9, 0), width=1.3)
    a.label((6.9, 0), "m", pos="right")
    a.segment((0, -0.5), (0, 3.5), color="muted", width=0.8)
    a.segment(I, P, width=1.0)
    a.segment(B, (0, 3), width=1.0)
    a.segment(P, A, color="accent", width=1.0)
    a.segment((0, 3), (6, 0), color="accent", width=1.0)
    for p, n, pos in ((O, "O", "below left"), (I, "I", "below"), (A, "A", "below"), (B, "B", "below"), ((6, 0), "S", "below"),
                      (P, "P", "left"), ((0, 3), "Q", "left")):
        a.point(p, n, pos=pos, r=2.0)
