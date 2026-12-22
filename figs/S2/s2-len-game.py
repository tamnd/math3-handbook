"""S2, Chapter 9, fig:len-game. The game Guess the length: on a line from 0 to 20 cm, Lan guesses 12 cm and Ben guesses 16 cm (above the line); the pencil measures 14 cm (below). Both are 2 cm away, so both get a point.

Method: line_with_ticks() of the kit with a tick at each centimetre and a number at each five; accent dots with the names above and the answer below. The code checks the two distances.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, line_with_ticks

SCALE = 0.42


ALT = ("A line from 0 to 20 with a tick at each centimetre and the numbers 0, 5, 10, 15 and 20. Coloured dots above "
       "it mark Lan: 12 and Ben: 16, and a dark dot at 14 has 14 cm below it.")


@figure("s2-len-game", size=(WIDE, 1.3), alt=ALT)
def game(c):
    kid(c)
    check("Lan", 14 - 12, 2)
    check("Ben", 16 - 14, 2)
    X = line_with_ticks(c, 0, 20, SCALE, 1, every=5, arrows="", labels=False)
    for v in (0, 5, 10, 15, 20):
        c.label((X(v), -0.2), str(v), pos="below", size="footnotesize", color="muted", gap=1.5)
    c.circle((X(14), 0), 0.09, color=None, fill="ink")
    c.label((X(14), -0.25), "14 cm", pos="below", size="large", math=False, gap=6)
    for v, who in ((12, "Lan"), (16, "Ben")):
        c.circle((X(v), 0), 0.09, color=None, fill="accent")
        c.label((X(v), 0.2), f"{who}: {v}", pos="above", color="accent", math=False, gap=1.5)
