"""F13, Chapter 3, fig:onot-opening. The first four moves of the game with 13 moves. The program plays the whole game, counts
the moves and checks that the ordinal of the state falls in each move.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

NEW = 3     # so many new boxes, one level lower


def move(state):
    """Take the last box, which has the smallest level, and put the new boxes in its place."""
    top = state[-1]
    return state[:-1] + [top - 1] * NEW if top else state[:-1]


def ordinal(state):
    return tuple(T.nat(level) for level in state)


GAME = [[2]]
while GAME[-1]:
    GAME.append(move(GAME[-1]))
assert len(GAME) - 1 == 13
assert all(ordinal(a) > ordinal(b) and a == sorted(a, reverse=True) for a, b in zip(GAME, GAME[1:]))
SHOW = GAME[:5]
TEX = [T.tex(ordinal(s)) for s in SHOW]
assert TEX == [r"\omega^{2}", r"\omega \cdot 3", r"\omega \cdot 2 + 3", r"\omega \cdot 2 + 2", r"\omega \cdot 2 + 1"]

HI = 0.95
ALT = ("Five states of a game with boxes, joined by four arrows. The first state is one box of level 2. Then there are "
       "three boxes of level 1. Then two boxes of level 1 and three boxes of level 0. The next two moves take away one "
       "box of level 0 each. In each state the last box has a thick edge. Under the states are the ordinals omega "
       "squared, omega times 3, omega times 2 + 3, omega times 2 + 2 and omega times 2 + 1.")


@figure("f13-onot-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    s, g, y = 0.44, 0.06, 1.05
    wide = [len(b) * (s + g) - g for b in SHOW]
    gap = (W - 0.5 - sum(wide)) / (len(SHOW) - 1)
    x = 0.2
    for k, boxes in enumerate(SHOW):
        for i, level in enumerate(boxes):
            last = i == len(boxes) - 1
            u = x + i * (s + g)
            c.polygon([(u, y), (u + s, y), (u + s, y + s), (u, y + s)], color="accent" if last else "muted",
                      width=1.6 if last else 0.5)
            c.label((u + s / 2, y + s / 2), str(level), pos="center", size="small")
        c.label((x + wide[k] / 2, 0.45), TEX[k], pos="center", size="small")
        x += wide[k]
        if k < len(SHOW) - 1:
            c.arrow((x + 0.14, y + s / 2), (x + gap - 0.14, y + s / 2), color="muted", width=0.8)
        x += gap
