"""C1, Chapter 3, fig:itp-divided-table. The divided difference table of the data of Example 3.3.

The points are 0, 1, 3, 4 and the values 1, 3, 1, 5. Each entry is the difference of its two neighbours on the left
divided by the difference of the two points at the ends of its column span. The program computes the table in exact
fractions, checks that the top edge gives the Newton form that takes the four values, and draws the triangle with
arrows from each entry to the entries that it feeds.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

X = [Fr(0), Fr(1), Fr(3), Fr(4)]
F = [Fr(1), Fr(3), Fr(1), Fr(5)]
T = [F[:]]
for k in range(1, 4):
    T.append([(T[k - 1][i + 1] - T[k - 1][i]) / (X[i + k] - X[i]) for i in range(4 - k)])
C = [T[k][0] for k in range(4)]
assert C == [1, 2, Fr(-1), Fr(2, 3)]


def newton(t):
    p, q = Fr(0), Fr(1)
    for k in range(4):
        p += C[k] * q
        q *= t - X[k]
    return p


assert [newton(x) for x in X] == F


def tex(q):
    if q.denominator == 1:
        return str(q.numerator)
    return ("-" if q < 0 else "") + rf"\tfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


ALT = ("A triangle of numbers in five columns. The first column lists the points 0, 1, 3, 4 and the second their values "
       "1, 3, 1, 5. The third column holds the first divided differences 2, -1, 4; the fourth the second differences "
       "-1, 5/3; the fifth the third difference 2/3. Each entry sits between the two entries to its left that it is "
       "made from, with arrows from them. The top edge 1, 2, -1, 2/3 is in the accent colour: the coefficients of the "
       "Newton form.")


@figure("c1-itp-divided-table", size=(FULL, 1.9), aspect="auto", alt=ALT)
def table(c):
    dx, dy = 1.3, 0.55
    for i, x in enumerate(X):
        c.label((-0.4, -2 * i * dy), f"x_{i} = {x}", pos="center", size="footnotesize", color="muted")
    for k in range(4):
        for i, v in enumerate(T[k]):
            p = (k * dx + 0.6, -(2 * i + k) * dy)
            c.label(p, tex(v), pos="center", color="accent" if i == 0 else "ink", size="footnotesize")
            if k > 0:
                for j in (0, 1):
                    q = ((k - 1) * dx + 0.6, -(2 * (i + j) + k - 1) * dy)
                    a = (q[0] + 0.28, q[1] + (p[1] - q[1]) * 0.2)
                    b = (p[0] - 0.3, p[1] - (p[1] - q[1]) * 0.2)
                    c.arrow(a, b, color="muted", width=style.CONSTR)
    for k, name in enumerate([r"f[x_i]", r"f[x_i, x_{i+1}]", r"f[x_i, \dots, x_{i+2}]", r"f[x_0, \dots, x_3]"]):
        c.label((k * dx + 0.6, 0.75), name, pos="center", size="footnotesize")
    c.view(-1.1, 4.8, -3.6, 1.0)
