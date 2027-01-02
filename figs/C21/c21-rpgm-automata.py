"""C21, Chapter 7, fig:rpgm-automata. The automata of grim trigger and of tit for tat, for one player.

Grim trigger has the states R (play C) and P (play D). It stays in R after (C, C), goes to P after every other
profile, and never leaves P. Tit for tat has one state for each action, and it moves to the state of the action that
the other player just played. The program runs both automata, as pairs of one automaton for each player, on all
sequences of profiles of length 4 and checks these rules against their definitions: grim trigger plays C in period t
if and only if (C, C) was played in all periods before t, and tit for tat plays in period t the action of the other
player in period t - 1, and C in period 0.
"""

from itertools import product

from mhb.figlib import figure

PROFILES = list(product("CD", repeat=2))


def grim_next(q, a):
    return "R" if q == "R" and a == ("C", "C") else "P"


def tft_next(q, other):
    return other


for hist in product(PROFILES, repeat=4):
    q = "R"
    t_states = ["C", "C"]
    for t, a in enumerate(hist):
        assert (q == "R") == all(b == ("C", "C") for b in hist[:t])
        for i in range(2):
            expect = "C" if t == 0 else hist[t - 1][1 - i]
            assert t_states[i] == expect
        q = grim_next(q, a)
        t_states = [tft_next(t_states[i], a[1 - i]) for i in range(2)]

R = 0.36
ALT = ("Two diagrams. Left, grim trigger: a circle with C, marked as the initial state by an arrow, has a loop "
       "labeled (C, C) and an arrow labeled else to a circle with D, which has a loop with no label. Right, tit for "
       "tat: a circle with C, marked as the initial state, and a circle with D. Each circle has a loop, labeled C "
       "at the circle C and D at the circle D. An arrow labeled D goes from C to D, and an arrow labeled C goes from "
       "D back to C.")


def state(p, c, act):
    p.circle(c, R, color="ink", width=0.9)
    p.label(c, act, pos="center")


def loop(p, c, label=None):
    x, y = c
    p.arc((x, y + R + 0.2), 0.22, -50, 230, color="ink", width=0.8, arrow="->")
    if label:
        p.label((x, y + R + 0.42), label, pos="above", size="footnotesize", gap=1.5)


@figure("c21-rpgm-automata", size=(4.6, 1.65), alt=ALT)
def automata(p):
    p.view(-0.75, 7.75, -0.75, 1.55)
    # grim trigger
    c, d = (0.5, 0.0), (2.6, 0.0)
    state(p, c, "C")
    state(p, d, "D")
    p.arrow((c[0] - 1.05, 0), (c[0] - R - 0.03, 0), width=0.8)
    loop(p, c, "(C, C)")
    loop(p, d)
    p.arrow((c[0] + R + 0.03, 0), (d[0] - R - 0.03, 0), width=0.8)
    p.text(((c[0] + d[0]) / 2, 0.02), "else", pos="above", size="footnotesize")
    # tit for tat
    c, d = (4.6, 0.0), (6.9, 0.0)
    state(p, c, "C")
    state(p, d, "D")
    p.arrow((c[0] - 1.05, 0), (c[0] - R - 0.03, 0), width=0.8)
    loop(p, c, "C")
    loop(p, d, "D")
    p.arrow((c[0] + R, 0.14), (d[0] - R, 0.14), width=0.8)
    p.label(((c[0] + d[0]) / 2, 0.16), "D", pos="above", size="footnotesize", gap=1.5)
    p.arrow((d[0] - R, -0.14), (c[0] + R, -0.14), width=0.8)
    p.label(((c[0] + d[0]) / 2, -0.16), "C", pos="below", size="footnotesize", gap=1.5)
