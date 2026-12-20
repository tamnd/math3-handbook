"""F5, Chapter 10, fig:ahier-limit. Guesses for K and guesses for Tot.

Top: the guess GuessK(e, s) for e = 2, 374, 22 against the stage s up to 800. Bottom: the guess of alg:ahier-limit
for the count-down program P_1298 and for Three = dec(1, 5), dec(1, 5), dec(1, 5), dec(0, 4), for s = 0, ..., 20, with a
filled square for the guess 1. The program computes every guess and checks the numbers of the text: P_2 switches at
stage 1 and P_374 at stage 749, P_22 comes back to its first configuration, so it never halts; the count-down guess
is 1 exactly at the odd stages, 30 times up to 60, and the other guess is 1 at stages 1, 2 and 3 only.
"""

from f5ahier import guess_k, guess_tot, loops
from f5kit import parse, program_of, show

from mhb.figlib import FULL, figure, tint

S_TOP, S_BOT = 800, 20
P2, P374, P22 = program_of(2), program_of(374), program_of(22)
assert [show(i) for i in P374] == ["dec(1, 0)", "dec(0, 1)"] and [show(i) for i in P22] == ["dec(0, 1)"]


def switch(prog, e):
    return next((s for s in range(S_TOP + 1) if guess_k(prog, e, s)), None)


SWITCH = {2: switch(P2, 2), 374: switch(P374, 374), 22: switch(P22, 22)}
assert SWITCH == {2: 1, 374: 749, 22: None} and loops(P22, 22)

COUNTDOWN = program_of(1298)
assert [show(i) for i in COUNTDOWN] == ["dec(1, 3)", "dec(0, 1)"]
THREE = parse("""
1 dec(1, 5)
2 dec(1, 5)
3 dec(1, 5)
4 dec(0, 4)
""")
assert all(guess_tot(COUNTDOWN, s) == s % 2 for s in range(61))
assert sum(guess_tot(COUNTDOWN, s) for s in range(61)) == 30
assert [s for s in range(61) if guess_tot(THREE, s)] == [1, 2, 3]
assert all(not loops(THREE, x) for x in range(3)) and all(loops(THREE, x) for x in range(3, 40))
ROWS = [(r"P_{1298}", [guess_tot(COUNTDOWN, s) for s in range(S_BOT + 1)]),
        (r"\mathtt{Three}", [guess_tot(THREE, s) for s in range(S_BOT + 1)])]

ALT = ("Top panel, stages 0 to 800: three step lines. P_2 rises from 0 to 1 at stage 1, P_374 rises at stage 749, "
       "P_22 stays at 0. Bottom panel, stages 0 to 20: two rows of squares. For P_1298 the squares at the odd "
       "stages are filled. For the program Three the squares at stages 1, 2 and 3 are filled.")

XT = 9.0 / S_TOP
XB = 0.43


@figure("f5-ahier-limit", size=(FULL, 2.4), alt=ALT)
def limit(c):
    c.view(-2.6, 9.6, -2.35, 2.4)
    for k, e in enumerate((2, 374, 22)):
        y = 1.9 - 0.75 * k
        c.label((-0.2, y + 0.15), f"P_{{{e}}}", pos="left", size="footnotesize")
        c.segment((0, y), (S_TOP * XT, y), color="light", width=0.3)
        s0 = SWITCH[e]
        if s0 is None:
            c.path([(0, y), (S_TOP * XT, y)], color="accent", width=0.9)
        else:
            c.path([(0, y), (s0 * XT, y), (s0 * XT, y + 0.32), (S_TOP * XT, y + 0.32)], color="accent", width=0.9)
            if e == 374:
                c.label((s0 * XT, y + 0.32), str(s0), pos="above left", size="scriptsize", color="muted")
    for s in range(0, S_TOP + 1, 200):
        c.tick((s * XT, 0.3), length=2.5, color="muted")
        c.label((s * XT, 0.3), str(s), pos="below", size="scriptsize", color="muted")
    c.label((S_TOP * XT + 0.2, 0.3), "s", pos="right", size="scriptsize", color="muted")
    for k, (name, g) in enumerate(ROWS):
        y = -0.75 - 0.6 * k
        c.label((-0.2, y), name, pos="left", size="scriptsize")
        for s, v in enumerate(g):
            x0 = s * XB
            c.path([(x0, y - 0.15), (x0 + 0.3, y - 0.15), (x0 + 0.3, y + 0.15), (x0, y + 0.15)], closed=True,
                   color="ink", width=0.3, fill=tint("accent", 0.35) if v else None)
    for s in range(0, S_BOT + 1, 5):
        c.label((s * XB + 0.15, -2.15), str(s), pos="center", size="scriptsize", color="muted")
