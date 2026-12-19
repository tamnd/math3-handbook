"""S24, Chapter 2, fig:nfo-quotient-sign (02-nfo-quotients.md).

y = (x - 1)/(x^2 - 4) with the vertical asymptotes x = -2 and x = 2 (dashed), the zero at x = 1, and the signs
- + - + of the four intervals written below the axis.
"""
from mhb.figlib import WIDE, figure

q = lambda x: (x - 1) / (x * x - 4)
signs = [q(-3), q(0), q(1.5), q(3)]
assert [v > 0 for v in signs] == [False, True, False, True] and q(1) == 0

ALT = ("The graph of y = (x - 1)/(x squared - 4) for x from minus 5 to 5, with dashed vertical lines at x = "
       "minus 2 and x = 2. Left of minus 2 the curve is below the axis and goes down along the line. Between minus "
       "2 and 2 it comes down from high up, crosses the axis at x = 1, and goes down along the line x = 2. Right "
       "of 2 it comes down from high up toward the axis. Below the axis the signs minus, plus, minus, plus mark "
       "the four intervals.")


@figure("s24-nfo-quotient-sign", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def quotient_sign(c):
    c.view(-5.3, 5.5, -4.3, 4.4)
    c.axes(-5, 5, -4, 4, xticks=[-4, -2, 1, 2, 4], xticklabels=["", "", "1", "", "4"], yticks=[-2, 2])
    # off the curve (above it at -4) and right of the dashed asymptotes
    for x, pos in ((-4, "above"), (-2, "below right"), (2, "below right")):
        c.label((x, 0), str(x), pos=pos, size="footnotesize", gap=2.6)
    for a in (-2, 2):
        c.segment((a, -4), (a, 4), color="muted", dash="dashed")
    c.function(q, -5, -2.02, n=300, ymax=4)
    c.function(q, -1.98, 1.98, n=400, ymax=4)
    c.function(q, 2.02, 5, n=300, ymax=4)
    c.point((1, 0), color="accent")
    for x, s in ((-3.6, "-"), (-0.5, "+"), (1.5, "-"), (3.6, "+")):
        c.label((x, -3.4), s, pos="center", color="accent")
