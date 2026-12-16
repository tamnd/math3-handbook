"""S24, Chapter 9, fig:sec-corner (02-sec-shrinking.md).

(a) The graph of y = |x| with secants from the origin: those to the right lie along the graph with slope 1, those to
the left with slope -1. (b) The secant slopes |h|/h against h: 1 for h > 0 and -1 for h < 0, with no common value at
h = 0.
"""
from mhb.figlib import WIDE, figure

HS = [s / n for n in range(1, 9) for s in (1, -1)]
assert all(abs(h) / h == (1 if h > 0 else -1) for h in HS)

ALT = ("Two panels. Panel a: the V-shaped graph of y = |x| for x from -2 to 2, with dots on both arms; the arm on "
       "the right has slope 1 and the arm on the left has slope -1. Panel b: the secant slope against the step h: "
       "dots at the height 1 for positive h and at the height -1 for negative h, with two hollow circles at h = 0.")


@figure("s24-sec-corner", size=(WIDE, 1.9), panels=2, aspect="auto", alt=ALT)
def corner(a, b):
    a.axes(-2.2, 2.2, -0.3, 2.2, xticks=[-2, -1, 1, 2], yticks=[1, 2])
    a.curve([(-2.1, 2.1), (0, 0), (2.1, 2.1)])
    for x in (-1.6, -0.8, -0.4, 0.4, 0.8, 1.6):
        a.point((x, abs(x)), color="muted", r=1.4)
    a.point((0, 0), color="ink")
    a.text((1.3, 1.3), "slope 1", pos="below right", size="footnotesize")
    a.text((-1.3, 1.3), "slope $-1$", pos="below left", size="footnotesize")
    a.caption = "the graph of $|x|$"
    b.axes(-1.15, 1.15, -1.4, 1.4, xlabel="h", ylabel="m", xticks=[-1, 1], yticks=[])
    for h in HS:
        b.point((h, abs(h) / h), color="accent", r=1.5)
    b.point((0, 1), color="ink", hollow=True, r=1.8)
    b.point((0, -1), color="ink", hollow=True, r=1.8)
    b.label((1.0, 1), "m = 1", pos="below", size="footnotesize")
    b.label((-1.0, -1), "m = -1", pos="above", size="footnotesize")
    b.caption = "the secant slopes"
