"""G8, Chapter 7, fig:svar-index.

(a) lambda_j = j^2 pi^2/L^2 - 1 for j = 1, 2, 3 as functions of L, from the value 3 on. (b) The index of a geodesic of the length L on
S^3, twice the number of j with j pi < L, for 0 < L <= 11. A full circle is a value, an open circle is not.

The program checks that lambda_j is 0 at j pi, and the index at L = 3, 4, 7, 10 and at the multiples of pi.
"""

import math

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

PI, TOP = math.pi, 11.0


def lam(j, L):
    return (j * PI / L) ** 2 - 1


def index(L):
    return 2 * sum(1 for j in range(1, 9) if lam(j, L) < -1e-12)


assert [index(L) for L in (3, 4, 7, 10)] == [0, 2, 4, 6]
assert [index(j * PI) for j in (1, 2, 3)] == [0, 2, 4] and all(abs(lam(j, j * PI)) < 1e-12 for j in (1, 2, 3))
TICKS = [(PI, r"\pi"), (2 * PI, r"2\pi"), (3 * PI, r"3\pi")]
ALT = ("On the left three falling curves that cross the horizontal axis at pi, 2 pi and 3 pi. On the right a staircase with the "
       "steps 0, 2, 4 and 6; each step ends with a full circle and the next one starts with an open circle.")


@figure("g8-svar-index", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def picture(a, b):
    p = Plot(a, (0, TOP), (-1.2, 3), xlabel="", ylabel=r"\lambda_j", W=3.0, H=2.2, yticks=[(-1, "-1"), (1, "1"), (2, "2")], origin=(0, 0))
    for (x, text), color in zip(TICKS, ("series1", "series2", "series3")):
        j = round(x / PI)
        p.f(lambda t: lam(j, t), x / 2, TOP, n=120, color=color, width=1.2)
        p.label((x / 2, 3), rf"\lambda_{j}", pos="above", color=color, gap=2)
        p.dot((x, 0), r=1.7, color=color)
        p.label((x, 0), text, pos="above right", gap=2)
    p.label((TOP + 0.55, 0), "L", pos="right", gap=3)
    q = Plot(b, (0, TOP), (0, 7), xlabel="L", ylabel="i", W=3.0, H=2.2, xticks=TICKS, yticks=[(2, "2"), (4, "4"), (6, "6")])
    for j in range(4):
        end = min((j + 1) * PI, TOP)
        q.path([(j * PI, 2 * j), (end, 2 * j)], color="ink", width=1.6)
        if j < 3:
            q.path([(end, 2 * j), (end, 2 * j + 2)], color="muted", width=0.5, dash="dashed")
    for j in range(1, 4):
        q.dot((j * PI, 2 * j - 2), r=1.9, color="ink")
        q.dot((j * PI, 2 * j), r=1.9, color="ink", hollow=True)
