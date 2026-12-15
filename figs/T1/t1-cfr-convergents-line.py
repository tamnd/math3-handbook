"""T1, Chapter 7, fig:cfr-convergents-line. The convergents of sqrt(2) on a number line.

sqrt(2) = [1; 2, 2, 2, ...] has the convergents 1, 3/2, 7/5, 17/12, 41/29, 99/70, 239/169. The even ones lie below sqrt(2) and
increase; the odd ones lie above and decrease. The program checks the order with exact integers.
"""

import math

from mhb.figlib import WIDE, figure

P, Q = [1, 3], [1, 2]
while len(P) < 7:
    P.append(2 * P[-1] + P[-2])
    Q.append(2 * Q[-1] + Q[-2])
assert list(zip(P, Q)) == [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169)]
# p^2 - 2 q^2 = (-1)^(n+1): below sqrt(2) for even n, above for odd n
assert all(P[n] ** 2 - 2 * Q[n] ** 2 == (-1) ** (n + 1) for n in range(7))
R = math.sqrt(2)
NAMES = ["1", r"\tfrac{3}{2}", r"\tfrac{7}{5}", r"\tfrac{17}{12}", r"\tfrac{41}{29}", r"\tfrac{99}{70}"]

ALT = ("A plot of the convergents p_n/q_n of sqrt 2 against n from 0 to 6, with a horizontal orange line at "
       "sqrt 2. The dots zigzag across the line: 1 below, 3/2 above, 7/5 below, 17/12 above, 41/29 below, closing "
       "in on the line so fast that from n = 3 on they seem to sit on it.")


@figure("t1-cfr-convergents-line", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def zigzag(c):
    def y(v):
        return 10 * (v - 0.9)

    c.axes(0, 6.4, 0, 6.2, xlabel="n", ylabel="", xticks=list(range(0, 7)), yticks=[y(1.0 + k / 10) for k in range(6)],
           yticklabels=["1", "1.1", "1.2", "1.3", "1.4", "1.5"], over=0.3, zero="")
    c.segment((0, y(R)), (6.4, y(R)), color="series2", width=0.7)
    c.label((6.4, y(R)), r"\sqrt 2", pos="right", size="footnotesize", color="series2")
    pts = [(n, y(P[n] / Q[n])) for n in range(len(P))]
    c.path(pts, color="muted", width=0.5)
    for n, v in pts:
        col = "series1" if n % 2 == 0 else "series3"
        c.point((n, v), color=col, r=1.6, label=NAMES[n] if n < 4 else None,
                pos="below right" if n % 2 == 0 else "above right", size="scriptsize")
