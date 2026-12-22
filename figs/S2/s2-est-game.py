"""S2, Chapter 7, fig:est-game. The game Quick estimate: (a) four cards make 46 + 38; (b) on a number line from 70 to 100, Lan's estimate 80 and Ben's estimate 90 (above the line), and the answer 84 (below): Lan is 4 away and Ben is 6 away.

Method: rounded rectangles for the cards in (a), with a plus between them; line_with_ticks() of the kit in (b), with a tick at each one and a number at each ten. The code checks the sum and the two distances.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, check, line_with_ticks

SCALE = 0.1


def card(c, x, d):
    c.rounded_rect(x, 0, x + 0.6, 0.85, 0.07, color="ink", width=0.8, fill=FILL)
    c.rounded_rect(x + 0.06, 0.06, x + 0.54, 0.79, 0.05, color=None, fill="white")
    c.text((x + 0.3, 0.425), str(d), size="Large")


ALT = ("(a) Four cards make 46 + 38: the cards 4 and 6, a plus sign, then the cards 3 and 8. (b) A number line from "
       "70 to 100 with a tick at each one: dots for Lan: 80 and Ben: 90 above the line, and a dark dot at 84 with "
       "84 below it.")


@figure("s2-est-game", size=(FULL, 1.5), panels=2, ratios=(0.9, 1.1), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    for x, d in ((0, 4), (0.65, 6), (1.75, 3), (2.4, 8)):
        card(a, x, d)
    a.text((1.5, 0.425), "+", size="Large")
    a.path([(0, -0.3), (3.0, 1.0)], color=None)
    a.caption = "46 + 38"
    check("sum", 46 + 38, 84)
    check("Lan", abs(84 - 80), 4)
    check("Ben", abs(90 - 84), 6)
    X = line_with_ticks(b, 70, 100, SCALE, 1, every=10, arrows="", labels=False)
    b.circle((X(84), 0), 0.08, color=None, fill="ink")
    b.label((X(84), -0.2), "84", pos="below", size="large", gap=1.5)
    for v, who in ((80, "Lan"), (90, "Ben")):
        b.circle((X(v), 0), 0.08, color=None, fill="accent")
        b.label((X(v), 0.2), f"{who}: {v}", pos="above", color="accent", math=False, gap=1.5)
    for v in (70, 100):
        b.label((X(v), -0.2), str(v), pos="below", size="footnotesize", color="muted", gap=1.5)
    b.path([(X(70) - 0.1, -0.7), (X(100) + 0.1, 0.8)], color=None)
    b.caption = "the estimates and the answer"
