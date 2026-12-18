"""N10, Chapter 7, fig:logi-covering. The covering graph of the intervals of a 3-cycle.

(a) The logistic map at the superstable parameter mu = 3.8318740552 of period 3, where 1/2 lies on the cycle
a < b < c with f(a) = b, f(b) = c and f(c) = a (here b = 1/2). With I = [a, b] and J = [b, c], the intermediate value
theorem gives f(I) containing J and f(J) containing I and J (prop:logi-covering). (b) The graph with an arrow
from K to L when f(K) contains L: I -> J, J -> I and J -> J. The program finds mu by Newton's method on
f^3(1/2) = 1/2 from 3.83, and checks the order of the cycle and the three coverings on a grid of the intervals.
"""

import math

from logikit import newton
from n10kit import cobweb_points, draw_graph, graph_square, logistic

from mhb.figlib import FULL, figure, style

MU = newton(3.83, 3)
assert abs(MU - 3.8318740552) < 1e-9
f = logistic(MU)
B = 0.5
C = f(B)
A = f(C)
assert abs(f(A) - B) < 1e-12 and A < B < C


def image(lo, hi, n=4000):
    ys = [f(lo + (hi - lo) * k / n) for k in range(n + 1)]
    return min(ys), max(ys)


FI, FJ = image(A, B), image(B, C)
assert FI[0] <= B + 1e-12 and FI[1] >= C - 1e-12          # f(I) contains J
assert FJ[0] <= A + 1e-12 and FJ[1] >= C - 1e-12          # f(J) contains I and J
CYC = cobweb_points(f, B, 3, y0=B)

ALT = ("Two panels. Left: the logistic hump at the period-three parameter with the dashed diagonal and the cobweb of "
       "the 3-cycle a, b, c, a closed loop of three steps; braces under the x axis mark I from a to b and J from b "
       "to c. Right: two nodes, I and J, with an arrow from I to J, an arrow from J back to I and a loop from J to "
       "itself.")


@figure("n10-logi-covering", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 0.8), alt=ALT)
def covering(a, b):
    graph_square(a, 0, 1, ticks=[])
    draw_graph(a, f, 0, 1)
    a.path(CYC, color="accent", width=style.VECTOR)
    for x, lab in [(A, "a"), (B, "b"), (C, "c")]:
        a.point((x, x), color="accent", r=1.6)
        a.helper((x, x), (x, 0))
        a.label((x, 0), lab, pos="below", gap=3)
    a.brace((B, -0.13), (A, -0.13), "I", amplitude=3)
    a.brace((C, -0.13), (B, -0.13), "J", amplitude=3)
    a.caption = r"the cycle $a \to b \to c \to a$"
    pi, pj = (0.0, 0.0), (2.0, 0.0)
    b.view(-0.7, 3.2, -1.1, 1.1)
    for p, lab in [(pi, "I"), (pj, "J")]:
        b.circle(p, 0.32, color="ink", width=style.VECTOR)
        b.label(p, lab, pos="center")
    b.path([(0.3, 0.16), (1.0, 0.36), (1.7, 0.16)], color="accent", width=style.VECTOR, arrow="->", smooth=True)
    b.path([(1.7, -0.16), (1.0, -0.36), (0.3, -0.16)], color="accent", width=style.VECTOR, arrow="->",
           smooth=True)
    loop = []
    for k in range(29):
        s = math.radians(-140 + 280 * k / 28)
        loop.append((2.55 + 0.28 * math.cos(s), 0.28 * math.sin(s)))
    b.path(loop, color="accent", width=style.VECTOR, arrow="->", smooth=True)
    b.caption = "the covering graph"
