"""C1, Chapter 11, fig:lmm-barrier. The highest order p of a k-step method against k = 1, ..., 8. Without the root
condition the highest order is 2k for implicit and 2k - 1 for explicit methods; with it, the first Dahlquist barrier
gives k + 1 for odd k, k + 2 for even k, and k for explicit methods. The dots are methods: AB_k (order k), the
k-step Adams-Moulton methods (order k + 1), BDF_k for k <= 6 (order k), the Milne-Simpson method (k = 2, order 4)
and the explicit 2-step method of order 3, which is not zero-stable. The program computes the orders of the drawn
methods from their coefficients and checks that the zero-stable ones lie on or below the barrier."""

from _lmm import MILNE, UNSTABLE, ab, am, bdf, order
from mhb.figlib import WIDE, figure

KS = list(range(1, 9))
bar = lambda k: k + 2 if k % 2 == 0 else k + 1
DOTS = []
for k in KS:
    DOTS.append(("AB", k, order(ab(k))[0]))
    DOTS.append(("AM", k, order(am(k + 1))[0]))
    if k <= 6:
        DOTS.append(("BDF", k, order(bdf(k))[0]))
DOTS.append(("Milne", 2, order(MILNE)[0]))
assert all(p <= bar(k) for _, k, p in DOTS), DOTS
assert ("Milne", 2, 4) in DOTS and order(UNSTABLE)[0] == 3 > 2

ALT = ("A plot of the order p against the number of steps k from 1 to 8. A grey dashed line p = 2k is the highest "
       "order without stability. A black staircase is the first Dahlquist barrier: k + 1 for odd k and k + 2 for "
       "even k. A lower line p = k is the barrier for explicit methods. Dots: Adams-Bashforth on the line p = k, "
       "BDF on the same line up to k = 6, Adams-Moulton at p = k + 1, Milne-Simpson at (2, 4) on the barrier, and an "
       "hollow black ring at (2, 3) for the unstable explicit method, above the explicit barrier.")


@figure("c1-lmm-barrier", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 8.8, 0, 12.5, xlabel="k", ylabel="p", xticks=KS, yticks=[2, 4, 6, 8, 10, 12], origin=(0, 0),
           zero="", over=0.05)
    c.polyline([(k, 2 * k) for k in range(1, 7)], color="muted", width=0.8, dash="dashed")
    c.label((6, 12), "p = 2k", pos="right", size="footnotesize", color="muted", gap=3)
    stair = []
    for k in KS:
        stair += [(k - 0.5, bar(k)), (k + 0.5, bar(k))]
    c.polyline(stair, color="ink", width=1.0)
    c.polyline([(0.5, 0.5), (8.5, 8.5)], color="ink", width=0.6, dash="dotted")
    off = {"AB": -0.12, "BDF": 0.12, "AM": 0, "Milne": 0}
    col = {"AB": "series1", "BDF": "series2", "AM": "series3", "Milne": "series4"}
    for name, k, p in DOTS:
        c.point((k + off[name], p), r=1.4, color=col[name])
    c.point((2, 3), r=1.8, color="ink", hollow=True)
    for name, (x, y), pos in (("AB, BDF", (8, 8), "below right"), ("AM", (8, 9), "right"),
                              ("Milne", (2, 4), "above left")):
        c.label((x, y), f"\\text{{{name}}}", pos=pos, size="footnotesize", gap=4)
