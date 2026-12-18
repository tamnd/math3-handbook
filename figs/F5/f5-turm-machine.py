"""F5, Chapter 2, fig:turm-machine. A Turing machine: a tape, a head and a finite control.

The tape is a row of cells, infinite in both directions, each holding a symbol of the alphabet, all but finitely many
blank. The head is on one cell. The finite control is in one of finitely many states. A step reads the symbol under
the head, and the transition for the state and the symbol says what to write, where to move and which state comes
next. The tape shown is the configuration 10 right 11 of the run of Succ on 1011, after two steps.
"""

from f5kit import SUCC, box, tape_row, tm_run, tm_uqv

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import text_size

RUN = tm_run(SUCC, "right", "1011")
assert tm_uqv(RUN[2]) == "10 right 11"
CELLS = "__1011__"   # positions -2 .. 5
HEAD = 2 + 2         # the head at position 2

ALT = ("A row of eight cells, with dots at both ends to show that the tape goes on: blank, blank, 1, 0, 1, 1, blank, "
       "blank. A triangle below the fifth cell, the head, is joined to a box below it, the finite control, which "
       "shows the state right and the transition: read a symbol, write a symbol, move L or R, go to a state.")


@figure("f5-turm-machine", size=(FULL, 1.9), alt=ALT)
def machine(c):
    cw, rh, x0 = 0.42, 0.34, 0.6
    tape_row(c, x0, 1.0, CELLS, cw, rh, head=HEAD)
    c.label((x0 - 0.25, 1.0 - rh / 2), r"\cdots", pos="center")
    c.label((x0 + len(CELLS) * cw + 0.25, 1.0 - rh / 2), r"\cdots", pos="center")
    hx = x0 + HEAD * cw + cw / 2
    c.polygon([(hx, 0.6), (hx - 0.12, 0.42), (hx + 0.12, 0.42)], fill="accent", color="accent")
    c.segment((hx, 0.42), (hx, 0.2), color="ink", width=0.6)
    box(c, hx - 1.0, -0.45, hx + 1.0, 0.2, r"\text{state } \mathit{right}", accent=True, math=True)
    for p, words in (((x0 - 0.45, 1.3), "tape: cells without end, all but finitely many blank"),
                     ((hx + 0.25, 0.5), "head: reads and writes one cell"),
                     ((hx + 1.15, 0.0), "finite control: one of finitely many states;"),
                     ((hx + 1.15, -0.36), "a step reads, writes, moves L or R, changes state")):
        w, h = text_size(words, "small")   # a fifth more room, for the longer translations
        c.text(p, words, pos="right", size="small", box=(1.2 * w, h))
