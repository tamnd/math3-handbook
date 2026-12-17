"""F5, Chapter 2, fig:turm-copy. The space-time diagram of the machine Copy on 011.

Copy turns w into w _ w. In each round it marks the next symbol of w by X (for 0) or Y (for 1), carries it in its
state past the blank to the end of the copy, writes it there, walks back to the mark and restores it. On a word of
length n it takes 2(n + 1)^2 steps; on 011 that is 32. The diagram is in two columns, steps 0 to 16 and 17 to 32.
The program runs the machine of f5kit, checks the output 011_011, and checks the count 2(n + 1)^2 on every word of
length at most 6.
"""

from itertools import product

from f5kit import COPY, spacetime, tm_run, tm_span, tm_uqv

from mhb.figlib import FULL, figure

for n in range(7):
    for w in product("01", repeat=n):
        w = "".join(w)
        r = tm_run(COPY, "q0", w)
        assert len(r) - 1 == 2 * (n + 1) ** 2, w
        if w:
            assert tm_uqv(r[-1]) == f"h {w}_{w}", w
RUN = tm_run(COPY, "q0", "011")
LO, HI = tm_span(RUN)
assert len(RUN) - 1 == 32 and (LO, HI) == (-1, 6)

ALT = ("Two grids side by side, the steps 0 to 16 and 17 to 32 of the run of Copy on 011, one row a step, eight "
       "cells wide, the cell under the head framed and the state on the right. The head goes back and forth between "
       "the marked symbol on the left (X or Y) and the end of the copy on the right, in longer and longer trips, "
       "and the last row shows 011, a blank, 011.")


@figure("f5-turm-copy", size=(FULL, 3.0), alt=ALT)
def copy(c):
    cw, rh = 0.2, 0.15
    spacetime(c, RUN[:17], 0.3, 0.0, cw, rh, LO, HI, size="scriptsize")
    x0 = 3.0
    spacetime(c, RUN[17:], x0, 0.0, cw, rh, LO, HI, size="scriptsize", first=17)
    c.text((0.3, 0.15), "steps 0 to 16", pos="right", size="small", color="accent")
    c.text((x0, 0.15), "steps 17 to 32", pos="right", size="small", color="accent")
