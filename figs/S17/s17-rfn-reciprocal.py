"""S17, Chapter 11, fig:rfn-reciprocal (01-rfn-reciprocal.md).

(a) y = 1/x with the line y = x dotted. (b) y = 1/x^2.
"""
from mhb.figlib import FULL, figure

r = lambda x: 1 / x
s = lambda x: 1 / x ** 2
for x in (0.5, 1, 2, 4):
    assert r(-x) == -r(x) and s(-x) == s(x) and r(r(x)) == x


@figure("s17-rfn-reciprocal", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt="Left: the hyperbola y = 1/x with one branch in the first quarter and one in the third, and the dotted line y = x through the points (1, 1) and (-1, -1). Right: the graph of y = 1/x squared, with both branches above the x-axis and rising steeply near the y-axis.")
def reciprocal(a, b):
    a.axes(-4, 4, -4, 4, xticks=[-2, 1, 2], yticks=[-2, 1, 2], yticklabels=["", "1", "2"], zero="")
    a.label((0, -2), "-2", pos="right", size="footnotesize", gap=2.6)
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.segment((-4, -4), (4, 4), dash="dotted")
    a.function(r, -4, -0.05, n=300, ymax=4, color="accent")
    a.function(r, 0.05, 4, n=300, ymax=4, color="accent")
    a.point((1, 1), "(1, 1)", pos="right", color="accent", size="footnotesize")
    a.point((-1, -1), color="accent")
    a.caption = "$y = 1/x$"
    b.axes(-4, 4, -1, 5, xticks=[-2, -1, 1, 2], yticks=[1, 2, 4])
    b.function(s, -4, -0.05, n=300, ymax=5, color="accent")
    b.function(s, 0.05, 4, n=300, ymax=5, color="accent")
    b.point((1, 1), "(1, 1)", pos="above right", color="accent", size="footnotesize")
    b.caption = "$y = 1/x^2$"
