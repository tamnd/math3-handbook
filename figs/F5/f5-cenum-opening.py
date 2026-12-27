"""F5, Chapter 8, fig:cenum-opening. Dovetailing lists K, and the order of the numbers is lost.

The program runs alg:halt-dovetail on the runs of P_x on x (f5halt.dovetail) for the stages 0 to 30, as the Go
function EnumerateK of examples/F5/ce does. It checks the list of the test TestEnumerateK: 29 members, the pairs
(9, 10), (20, 21) and (27, 28) listed in reverse, and 22 missing, since P_22 = dec(0, 1) never halts.
"""

from f5halt import dovetail, halts, steps
from f5kit import program_of

from mhb.figlib import FULL, figure

N = 30
FOUND, _ = dovetail(lambda x, b: steps(program_of(x), x, limit=b), N)
LIST = [x for x, _, _ in FOUND]
assert LIST == [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 20, 23, 24, 25, 26, 28,
                27, 29]
assert program_of(22) == [("dec", 0, 1)] and not halts(program_of(22), 22)
SWAPS = [(LIST[i + 1], LIST[i]) for i in range(len(LIST) - 1) if LIST[i] > LIST[i + 1]]
assert SWAPS == [(9, 10), (20, 21), (27, 28)]
CROSS = {x for p in SWAPS for x in p}

ALT = ("Two rows of numbers. The top row holds 0 to 29 in order; the bottom row holds the 29 members of K in the "
       "order in which dovetailing lists them in the stages 0 to 30. Lines join each number to its place below. They "
       "are vertical up to 21, except that the lines of 9 and 10 cross and those of 20 and 21 cross. 22 has no line "
       "and is marked as never halting. After it the lines lean one place to the left, but the lines of 27 and 28 "
       "cross.")

DX = 0.45


@figure("f5-cenum-opening", size=(FULL, 1.45), alt=ALT)
def opening(c):
    c.view(-1.6, DX * N + 0.1, -1.15, 0.45)
    c.text((-0.1, 0.0), "numbers", pos="left", size="scriptsize", color="muted")
    c.text((-0.1, -0.8), "listed", pos="left", size="scriptsize", color="muted")
    pos = {x: i for i, x in enumerate(LIST)}
    for x in range(N):
        c.label((DX * x, 0.0), str(x), pos="center", size="scriptsize",
                color="accent" if x in CROSS else "muted" if x not in pos else "ink")
        if x in pos:
            c.path([(DX * x, -0.12), (DX * pos[x], -0.68)], color="accent" if x in CROSS else "light",
                   width=0.6 if x in CROSS else 0.4)
    for i, x in enumerate(LIST):
        c.label((DX * i, -0.8), str(x), pos="center", size="scriptsize", color="accent" if x in CROSS else "ink")
    c.label((DX * 22, 0.12), r"\text{never halts}", pos="above", size="tiny", color="muted")
