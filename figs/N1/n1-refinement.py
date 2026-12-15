"""N1, Chapter 10, fig:ri-refinement. A new point of the partition raises the lower sum and lowers the upper sum.

The function f(x) = 0.8 + 0.9 x - 0.3 x^2 on [0, 3], with its maximum 1.475 at 1.5. (a) The partition P = {0, 1, 3}:
the lower rectangles (dark) and the upper rectangles (light). (b) The refinement P' = P with the point 2.2 added. The
dashed lines are the old rectangles over [1, 3]. Over [1, 2.2] the supremum stays 1.475, and over [2.2, 3] it drops to
f(2.2) = 1.328; the infimum over [1, 2.2] rises from 0.8 to 1.328. So U(f, P') < U(f, P) and L(f, P') > L(f, P).
The program computes the four sums with fractions and checks the two inequalities and the changes 0.1176 and 0.6336.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style


def f(x):
    return Fr(4, 5) + Fr(9, 10) * x - Fr(3, 10) * x * x


def ext(lo, hi):
    vals = [f(lo), f(hi)] + ([f(Fr(3, 2))] if lo < Fr(3, 2) < hi else [])
    return min(vals), max(vals)


def sums(P):
    lo = sum(ext(P[k - 1], P[k])[0] * (P[k] - P[k - 1]) for k in range(1, len(P)))
    hi = sum(ext(P[k - 1], P[k])[1] * (P[k] - P[k - 1]) for k in range(1, len(P)))
    return lo, hi


P = [Fr(0), Fr(1), Fr(3)]
Q = [Fr(0), Fr(1), Fr(11, 5), Fr(3)]
L1, U1 = sums(P)
L2, U2 = sums(Q)
assert f(Fr(11, 5)) == Fr(332, 250) and U1 - U2 == Fr(147, 1250) and L2 - L1 == Fr(396, 625)


def panel(c, parts, old=None):
    c.axes(0, 3.3, 0, 1.75, xlabel="x", ylabel="y", xticks=[float(x) for x in Q], xticklabels=["0", "1", "2.2", "3"], yticks=[1])
    for k in range(1, len(parts)):
        x0, x1 = float(parts[k - 1]), float(parts[k])
        m, s = (float(v) for v in ext(parts[k - 1], parts[k]))
        c.region([(x0, m), (x1, m), (x1, s), (x0, s)], color="accent", k=0.88, edge="ink", width=style.CONSTR)
        c.region([(x0, 0), (x1, 0), (x1, m), (x0, m)], color="accent", k=0.6, edge="ink", width=style.CONSTR)
    if old:
        for y in old:
            c.segment((1, y), (3, y), color="ink", width=style.CTRL, dash="dashed")
    c.function(lambda x: float(f(x)), 0, 3.1)


@figure("n1-refinement", size=(FULL, 1.9), panels=2, aspect="auto", alt="Two copies of a hump-shaped curve with rectangles under it and over it. On the right one more partition point at 2.2 splits the second piece; the new upper rectangle on the right piece is lower and the new lower rectangle on the left piece is higher than the dashed old ones.")
def refinement(a, b):
    panel(a, P)
    a.caption = r"$P = \{0, 1, 3\}$"
    panel(b, Q, old=[0.8, 1.475])
    b.caption = r"$P' = P \cup \{2.2\}$"
