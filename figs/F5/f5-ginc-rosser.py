"""F5, Chapter 9, fig:ginc-rosser. Rosser's race on the toy theory for e = 0, 2 and 22.

A proof at the stage s is a run of P_e on e that halts within s steps with output 0, and a refutation is one that
halts with another output. The program runs the race of alg:ginc-rosser as Race and Toy of examples/F5/arith do in
the test TestRace: for e = 0 (the empty program) a proof wins at stage 0, for e = 2 (inc(0)) a refutation wins at
stage 1, and for e = 22 (dec(0, 1), which never halts) nothing comes in 50 stages.
"""

from f5ginc import race
from f5kit import program_of

from mhb.figlib import FULL, figure

LIMIT = 50
CASES = [(0, 1, 0), (2, 0, 1), (22, -1, LIMIT)]
for e, winner, stage in CASES:
    assert race(e, LIMIT) == (winner, stage)
assert program_of(0) == [] and program_of(2) == [("inc", 0)] and program_of(22) == [("dec", 0, 1)]

ALT = ("Three horizontal tracks of stages from 0 to 50, one for each e. For e = 0, the empty program, a filled dot "
       "at stage 0, and the end of the track says proof, output 1. For e = 2, the program inc(0), a dot at stage 1, "
       "and the words refutation, output 0. For e = 22, the program dec(0, 1), the track is dashed to stage 50 "
       "with no dot, and the end says nothing.")

X0, X1 = 2.6, 9.6


def sx(s):
    return X0 + (X1 - X0) * s / LIMIT


@figure("f5-ginc-rosser", size=(FULL * 0.9, 1.35), alt=ALT)
def rosser(c):
    c.view(-0.4, 13.2, -1.45, 0.75)
    for s in (0, 10, 20, 30, 40, 50):
        c.label((sx(s), 0.42), str(s), pos="center", size="tiny", color="muted")
    c.label((sx(25), 0.42), r"\text{stage}", pos="above", size="tiny", color="muted", gap=6)
    progs = {0: r"\text{empty}", 2: r"\mathrm{inc}(0)", 22: r"\mathrm{dec}(0, 1)"}
    for k, (e, winner, stage) in enumerate(CASES):
        y = -0.6 * k
        c.label((0.0, y), f"e = {e}", pos="right", size="scriptsize")
        c.label((1.2, y), progs[e], pos="right", size="tiny", color="muted")
        if winner < 0:
            c.segment((sx(0), y), (sx(LIMIT), y), color="muted", width=0.5, dash="dashed")
            c.label((sx(LIMIT) + 0.1, y), r"\text{nothing}", pos="right", size="scriptsize", color="muted")
        else:
            c.segment((sx(0), y), (sx(LIMIT), y), color="light", width=0.4)
            c.point((sx(stage), y), r=2.2, color="accent")
            word = r"\text{proof, output } 1" if winner else r"\text{refutation, output } 0"
            c.label((sx(LIMIT) + 0.1, y), word, pos="right", size="scriptsize", color="accent")
