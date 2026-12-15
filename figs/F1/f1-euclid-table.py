"""F1, Chapter 8, fig:euclid-table. The steps of Euclid's algorithm for 252 and 198.

Each row is one division a = q b + r. The divisor b and the remainder r of a row become the a and the b of the next
row, as the arrows show. The last nonzero remainder, 18, is the gcd. The method: the program runs the algorithm,
checks each row, and checks the result against math.gcd.
"""

import math

from mhb.figlib import figure

ROWS = []
a, b = 252, 198
while b:
    q, r = divmod(a, b)
    ROWS.append((a, q, b, r))
    a, b = b, r
assert ROWS == [(252, 1, 198, 54), (198, 3, 54, 36), (54, 1, 36, 18), (36, 2, 18, 0)]
assert a == math.gcd(252, 198) == 18

ALT = ("Four rows: 252 = 1 times 198 + 54, 198 = 3 times 54 + 36, 54 = 1 times 36 + 18, 36 = 2 times 18 + 0. "
       "Arrows go from each divisor down-left to the next row's dividend, and from each remainder to the next row's "
       "divisor. The remainder 18 is marked as the gcd.")

XA, XQ, XB, XR = 0.0, 0.75, 1.3, 2.05   # the columns of a, q, b and r
DY = 0.62


@figure("f1-euclid-table", size=(2.4, 1.6), alt=ALT)
def table(c):
    for i, (a, q, b, r) in enumerate(ROWS):
        y = -i * DY
        c.label((XA, y), str(a), pos="left", gap=0)
        c.label((XA + 0.3, y), "=", pos="center")
        c.label((XQ, y), rf"{q} \cdot", pos="center")
        c.label((XB, y), str(b), pos="center", color="accent" if b == 18 else "ink")
        c.label((XB + 0.38, y), "+", pos="center")
        c.label((XR, y), str(r), pos="center", color="accent" if r == 18 else "ink")
        if i + 1 < len(ROWS):
            c.arrow((XB - 0.12, y - 0.13), (XA - 0.1, y - DY + 0.15), color="muted", width=0.5)
            c.arrow((XR - 0.08, y - 0.13), (XB + 0.1, y - DY + 0.15), color="muted", width=0.5)
    c.text((XR + 0.2, -2 * DY), r"$= \gcd$", pos="right", color="accent", size="footnotesize")
