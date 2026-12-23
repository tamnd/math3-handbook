"""S2, Chapter 2, fig:count-guess-game. A game of Guess my number: Ben's seven guesses, one line each, from the top. Each line from 0 to 1000 shows the guess and, tinted, the part of the line where Kim's number can still be after her answer.

Method: the guesses and the answers come from the secret number 340: the code gives the answer "more" or "less" by comparing, and keeps the interval of the numbers still possible, which it tints; the last guess is the number. Each line is line_with_ticks() from 0 to 1000 with a tick at each hundred; only the bottom line has the numbers.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import LIGHT, check, line_with_ticks

SECRET = 340
GUESSES = (500, 250, 380, 320, 350, 335, 340)
S = 0.0105
RH = 0.62


ALT = ("Seven number lines from 0 to 1000, one under the other, each with a tick at every hundred. Each line has a "
       "dot at a guess and a tinted part that gets shorter line by line: 1. less at 500, 2. more at 250, 3. less at "
       "380, 4. more at 320, 5. less at 350, 6. more at 335, and 7. yes at 340.")


@figure("s2-count-guess-game", size=(FULL, 3.3), alt=ALT)
def game(c):
    kid(c)
    lo, hi = 0, 1000
    n = len(GUESSES)
    for i, g in enumerate(GUESSES):
        y = (n - 1 - i) * RH
        if g < SECRET:
            word, lo = "more", g + 1
        elif g > SECRET:
            word, hi = "less", g - 1
        else:
            word, lo, hi = "yes", g, g
        check("in range", lo <= SECRET <= hi, True)
        x0 = 1.9
        if word != "yes":
            c.polygon([(x0 + lo * S, y - 0.14), (x0 + hi * S, y - 0.14), (x0 + hi * S, y + 0.14),
                       (x0 + lo * S, y + 0.14)], color=None, fill=LIGHT)
        X = line_with_ticks(c, 0, 1000, S, 100, y=y, x0=x0, size="footnotesize", labels=(i == n - 1),
                            arrows="", over=0.0)
        c.point((X(g), y), color="accent", r=2.2)
        c.label((X(g), y + 0.1), str(g), pos="above", size="footnotesize", color="accent", gap=0.8)
        c.label((0.0, y), f"{i + 1}. {word}", pos="right", size="normalsize", gap=0, math=False)
    check("found", GUESSES[-1], SECRET)
