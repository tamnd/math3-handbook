"""F13, Chapter 12, fig:impd-game. The positions of the game "say a number" with their stages.
"""

from math import cos, radians, sin

from mhb.figlib import FULL, figure

NUMBERS = 5   # the positions 0, ..., 4 are drawn, and dots stand for the others
# The stages by the rule: the stage of a position is the least ordinal above the stages of all its successors.
STAGE = {}
for k in range(NUMBERS):
    STAGE[k] = STAGE[k - 1] + 1 if k else 0
assert STAGE == {k: k for k in range(NUMBERS)}

HI = 1.75
ALT = ("At the lower left are the positions 0, 1, 2, 3, 4 and dots in a row, with an arrow from each number to the number before it. The position say stands above to the right, with an arrow down to each of the numbers and to the dots. "
       "The position start is to the right of say, with one arrow to say. At the far right the position pass stands alone, with an arrow that leads back to itself. Under a line at the bottom are the stages: "
       "0, 1, 2, 3, 4 below the numbers, omega below say, omega plus 1 below start, and the word none below pass.")


@figure("f13-impd-game", size=(FULL, HI), alt=ALT)
def game(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    low, high, r = 1.35, h - 0.35, 0.27
    xs = [1.5 + 1.15 * k for k in range(NUMBERS)]
    dots = xs[-1] + 1.15
    say, start, off = 8.75, 10.55, 12.35
    c.segment((0.05, 0.75), (w - 0.05, 0.75), color="light", width=0.8)
    c.text((0.05, 0.38), "stage", pos="right", size="footnotesize", color="muted", gap=0)
    for x in xs + [dots]:
        d = ((x - say + 0.5) ** 2 + (high - low) ** 2) ** 0.5
        a, b = (x - say + 0.5) / d, (low - high) / d
        c.arrow((say - 0.5, high), (x - (r + 0.06) * a, low - (r + 0.06) * b), color="muted", width=0.7)
    for k, x in enumerate(xs):
        c.arrow(((xs + [dots])[k + 1] - r - 0.03, low), (x + r + 0.04, low), color="ink", width=0.9)
        c.circle((x, low), r, color="ink", width=0.8, fill="white", layer=4)
        c.label((x, low), str(k), pos="center", size="small")
        c.label((x, 0.38), str(STAGE[k]), pos="center", size="small", color="accent")
    c.label((dots, low), r"\cdots", pos="center", size="small")
    c.label((dots, 0.38), r"\cdots", pos="center", size="small", color="accent")
    c.arrow((start - 0.52, high), (say + 0.54, high), color="ink", width=0.9)
    for x, t, s in ((say, "say", r"\omega"), (start, "start", r"\omega + 1"), (off, "pass", None)):
        c.rounded_rect(x - 0.5, high - 0.26, x + 0.5, high + 0.26, 0.1, color="ink" if s else "muted", width=0.8, fill="white", layer=4)
        c.text((x, high), rf"\strut {t}", size="small")
        if s:
            c.label((x, 0.38), s, pos="center", size="small", color="accent")
        else:
            c.text((x, 0.38), "none", size="footnotesize", color="muted")
            loop = [(x + 0.42 * cos(radians(a)), high - 0.6 + 0.42 * sin(radians(a))) for a in range(48, -230, -4)]
            c.path(loop, color="ink", width=0.9, arrow="->")
