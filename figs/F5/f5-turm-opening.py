"""F5, Chapter 2, fig:turm-opening. The space-time diagram of the binary successor on 1011.

Row t is the tape after t steps, time going down the page, with the cell under the head framed and the state on the
right. The machine Succ of prop:turm-binary-successor walks right to the end of 1011, turns the two last 1s into 0s
with a carry, writes 1 in place of the 0, and walks back to the first symbol. The program runs the machine of f5kit
and checks the 10 steps and the output 1100 that the text states.
"""

from f5kit import SUCC, spacetime, tm_output, tm_run, tm_span

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import text_size

RUN = tm_run(SUCC, "right", "1011")
assert len(RUN) - 1 == 10 and tm_output(RUN[-1]) == ("1100", True)
LO, HI = tm_span(RUN)
assert (LO, HI) == (-1, 4)

ALT = ("A grid of 11 rows and 6 columns. Row 0 shows the tape _1011_ with the head on the first 1, state right. In rows "
       "1 to 4 the head moves right one cell a row until it reaches the blank after the input; in rows 5 to 7 it moves "
       "left, turning 1, 1 into 0, 0 and then the 0 into 1 (state carry); in rows 8 and 9 it walks back left (state "
       "back) to the blank before the word, and row 10 shows 1100 with the head on the first 1 in the state h.")


@figure("f5-turm-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    c.text((0.0, 0.2), "the tape after t steps, time going down", pos="right", color="accent", size="small")
    spacetime(c, RUN, 0.3, 0.0, 0.32, 0.2, LO, HI)
    for y, words in ((-0.4, "walk right to the end"), (-1.2, "add 1 from the right, with a carry"),
                     (-1.8, "walk back to the first symbol")):
        w, h = text_size(words, "small")   # a fifth more room, for the longer translations
        c.text((3.0, y), words, pos="right", size="small", box=(1.2 * w, h))
    for y0, y1 in ((-0.0, -0.98), (-1.0, -1.58), (-1.6, -2.18)):
        c.path([(2.85, y0 - 0.02), (2.9, y0 - 0.02), (2.9, y1), (2.85, y1)], color="muted", width=0.4)
