"""S24, Chapter 1, fig:twf-reciprocal (01-twf-powers.md).

The graph of y = 1/x for 0.25 <= |x| <= 4: two branches, in the first and the third quadrant. The axes are its
asymptotes. The points (2, 1/2) and (-2, -1/2) are symmetric in the origin, because 1/x is odd; (2, 1/2) and
(1/2, 2) are symmetric in the dashed line y = x, because y = 1/x and x = 1/y say the same.
"""
from mhb.figlib import WIDE, figure

f = lambda x: 1 / x
assert f(2) == 0.5 and f(-2) == -0.5 and f(0.5) == 2 and f(f(3.0)) == 3.0

ALT = ("The graph of y = 1 over x: one branch in the first quadrant and one in the third, each coming close to the "
       "axes without touching them. The dashed line y = x crosses the branches at (1, 1) and (-1, -1). Marked "
       "points: (2, 1/2) and (1/2, 2), mirror images in y = x, and (-2, -1/2), the image of (2, 1/2) under a half "
       "turn about the origin.")


@figure("s24-twf-reciprocal", size=(WIDE * 0.75, 2.6), alt=ALT)
def reciprocal(c):
    c.view(-4.3, 5.0, -4.3, 5.0)
    c.axes(-4, 4.4, -4, 4.4, xticks=[-2, 2], yticks=[-2, 2], xticklabels=["", "2"], yticklabels=["", "2"],
           zero="")
    # The left branch crosses the ticks at -2 and the line y = x runs through the origin: set those labels
    # on the clear side.
    c.label((-2, 0), "-2", pos="above", size="footnotesize", gap=2.6)
    c.label((0, -2), "-2", pos="right", size="footnotesize", gap=2.6)
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    c.segment((-3.6, -3.6), (3.8, 3.8), color="muted", dash="dashed", width=0.5)
    c.function(f, 0.25, 4, color="accent")
    c.function(f, -4, -0.25, color="accent")
    c.point((2, 0.5), r"\left(2, \tfrac{1}{2}\right)", pos="above right", size="footnotesize")
    c.point((0.5, 2), r"\left(\tfrac{1}{2}, 2\right)", pos="right", size="footnotesize")
    c.point((-2, -0.5), r"\left(-2, -\tfrac{1}{2}\right)", pos="below left", size="footnotesize")
    c.label((3.8, 3.8), "y = x", pos="right", size="footnotesize", color="muted")
