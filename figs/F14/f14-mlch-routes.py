"""F14, Chapter 2, fig:mlch-routes. The shortest and the longest route for five factors, with the measure as height.

The program computes the measure of each word, checks both routes step by step, and checks with all routes of the graph
that 3 is the least and 6 is the greatest number of steps.
"""

from mhb.figlib import FULL, figure

from _words14 import LONG, SHORT, measure, steps, tex


def lengths(w):
    s = steps(w)
    return {0} if not s else {1 + n for v in s for n in lengths(v)}


assert (min(lengths(SHORT[0])), max(lengths(SHORT[0]))) == (3, 6)
assert [measure(w) for w in SHORT] == [10, 7, 5, 4] and [measure(w) for w in LONG] == [10, 9, 8, 7, 6, 5, 4]

ALT = ("Seven horizontal lines for the measures 10 to 4. Both routes begin at (((ab)c)d)e on the line 10 and end at "
       "a(b(c(de))) on the line 4. The left route has the points ((ab)c)(de) at 7 and (ab)(c(de)) at 5, and its arrows "
       "have the numbers 3, 2 and 1. The right route is dashed and has five points between, one on each line.")


@figure("f14-mlch-routes", size=(FULL, 3.0), alt=ALT)
def routes(a):
    h = 0.75
    for m in range(4, 11):
        cuts = [0.0] + [c for c, on in (((2.2, 3.4), m in (7, 5)), ((3.05, 3.4), m == 6), ((6.6, 7.8), 4 < m < 10)) if on
                        for c in c] + [10.0]       # the line leaves room for the words
        for x0, x1 in zip(cuts[::2], cuts[1::2]):
            a.segment((x0, h * m), (x1, h * m), color="light", width=0.5)
        a.label((0.0, h * m), str(m), pos="left", size="footnotesize", color="muted")
    a.label((0.0, h * 10 + 0.42), "m", pos="left", size="footnotesize", color="muted")
    for route, x, dash, side in ((SHORT, 3.4, "solid", "left"), (LONG, 6.6, "dashed", "right")):
        at = [(5.0 if i in (0, len(route) - 1) else x, h * measure(w)) for i, w in enumerate(route)]
        for i, (p, q) in enumerate(zip(at, at[1:])):
            n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            u = ((q[0] - p[0]) / n * 0.1, (q[1] - p[1]) / n * 0.1)
            a.path([(p[0] + u[0], p[1] + u[1]), (q[0] - u[0], q[1] - u[1])], color="accent", width=1.3, dash=dash,
                   arrow="->")
            if route is SHORT:
                fall = measure(route[i]) - measure(route[i + 1])
                a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(fall), pos=[150, "left", 210][i],
                        size="footnotesize", color="accent")
        for p, w in list(zip(at, route))[1:-1]:
            a.point(p, color="ink", r=2.0)
            a.label(p, tex(w), pos=side, size="footnotesize")
    for w, pos in ((SHORT[0], "above"), (SHORT[-1], "below")):
        a.point((5.0, h * measure(w)), color="ink", r=2.4)
        a.label((5.0, h * measure(w)), tex(w), pos=pos, size="footnotesize")
