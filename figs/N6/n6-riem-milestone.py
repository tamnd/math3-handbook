"""N6, Chapter 1, fig:riem-milestone. Averages over shrinking windows, the goal of the volume.

The function f = 1_[0, 1] and its window averages A_h f(x) = (1/(2h)) times the length of [x - h, x + h] meet [0, 1].
(a) The graph of f, and below the axis the windows of half width h = 0.2 around x = -1/4, 0 and 1/2.
(b) A_h f(x) against h for the same three points. As h shrinks, the average tends to f(x) = 0 at x = -1/4 and to
f(x) = 1 at x = 1/2, but to 1/2 at the jump x = 0. The Lebesgue differentiation theorem says that the averages of
an integrable function tend to its value at almost every point; here the exceptions are the two jumps 0 and 1.

The program checks the three limits and the formula A_h f(1/2) = 1/(2h) for h >= 1/2.
"""

from mhb.figlib import FULL, figure


def avg(x, h):
    return max(0.0, min(x + h, 1.0) - max(x - h, 0.0)) / (2 * h)


XS = [(-0.25, "-\\tfrac14", "series3"), (0.0, "0", "series2"), (0.5, "\\tfrac12", "series1")]
HS = [0.001 + 0.0025 * j for j in range(360)]
assert abs(avg(-0.25, 1e-4)) < 1e-12 and abs(avg(0.0, 1e-4) - 0.5) < 1e-12 and abs(avg(0.5, 1e-4) - 1) < 1e-12
assert all(abs(avg(0.5, h) - 1 / (2 * h)) < 1e-12 for h in HS if h >= 0.5)
W = 0.2
ALT = ("Two panels. Left: the graph of a function that is 1 on [0, 1] and 0 elsewhere, with three short windows "
       "drawn below the axis around -1/4, 0 and 1/2. Right: three curves of the window average against the half "
       "width h, for h up to 0.9. As h goes to 0 the curves tend to 0, 1/2 and 1, marked by open dots on the vertical axis.")


@figure("n6-riem-milestone", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def milestone(a, b):
    a.axes(-0.6, 1.5, 0, 1.2, xlabel="x", ylabel="", xticks=[1], yticks=[1], xticklabels=["1"],
           yticklabels=["1"], origin=(0, 0), zero="", over=0.15)
    a.segment((-0.6, 0), (0, 0), color="ink", width=1.1)
    a.segment((0, 1), (1, 1), color="ink", width=1.1)
    a.segment((1, 0), (1.5, 0), color="ink", width=1.1)
    a.point((0, 1), color="ink", r=1.5)
    a.point((1, 1), color="ink", r=1.5)
    for k, (x, name, col) in enumerate(XS):
        y = -0.2 - 0.17 * k
        a.segment((x - W, y), (x + W, y), color=col, width=1.4)
        a.point((x, y), color=col, r=1.4)
        a.label((x - W, y), name, pos="left", color=col, size="footnotesize", gap=2)
    a.caption = r"$f = 1_{[0,1]}$, windows of half width $h$"
    b.axes(0, 0.9, 0, 1.1, xlabel="h", ylabel="", xticks=[0.5], yticks=[0.5, 1],
           xticklabels=[r"\tfrac12"], yticklabels=[r"\tfrac12", "1"], zero="", over=0.12)
    for x, name, col in XS:
        b.path([(h, avg(x, h)) for h in HS], color=col, width=1.1)
        b.point((0, avg(x, 1e-9)), color=col, hollow=True, r=1.7)
        b.label((0.015, avg(x, 0.015)), f"x = {name}", pos="above right", color=col, size="footnotesize")
    b.caption = r"$A_h f(x)$ as $h \to 0$"
