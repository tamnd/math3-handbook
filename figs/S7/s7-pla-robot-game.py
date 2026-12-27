"""S7, Chapter 1, fig:pla-robot-game. The board of the game Robot turns: 6 by 4 squares, rocks on 4 squares, the
robot in the bottom left corner facing north, and a flag. The cards F F R F F F L F take the robot to the flag.
F moves one square forward; R is a quarter turn clockwise and L a quarter turn anticlockwise.

Method: the program runs the cards on the board, checks that the robot never leaves the board or lands on a rock,
and checks that it ends on the flag; the drawn path is the list of squares it visits.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import LIGHT, SHADE, grid, kid, rect, robot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

W, H = 6, 4
ROCKS = {(1, 1), (2, 1), (2, 3), (4, 2)}
START, FLAG = (0, 0), (3, 3)
CARDS = "FFRFFFLF"
STEP = {90: (0, 1), 0: (1, 0), 270: (0, -1), 180: (-1, 0)}


def run(cards):
    at, face, seen = START, 90, [START]
    for k in cards:
        if k == "F":
            at = (at[0] + STEP[face][0], at[1] + STEP[face][1])
            assert 0 <= at[0] < W and 0 <= at[1] < H and at not in ROCKS
            seen.append(at)
        else:
            face = (face + (-90 if k == "R" else 90)) % 360
    return seen, face


PATH, FACE = run(CARDS)
assert PATH[-1] == FLAG


def mid(s):
    return (s[0] + 0.5, s[1] + 0.5)


@figure("s7-pla-robot-game", size=(WIDE, 2.4), alt="A board of 6 by 4 squares. A robot sits in the bottom left square and faces up. Four squares have rocks. A flag is on the top row. A path goes up two squares, right three squares and up one square to the flag. Under the board are eight cards: F F R F F F L F.")
def pla_robot_game(c):
    kid(c, "normalsize")
    for s in ROCKS:
        rect(c, s[0], s[1], s[0] + 1, s[1] + 1, fill=SHADE, width=0.1, color=SHADE)
    grid(c, 0, 0, W, H, color="ink", width=0.5)
    c.path([mid(s) for s in PATH], color="accent", width=1.6, arrow="->")
    x, y = mid(FLAG)
    c.segment((x, y), (x, y + 0.44), width=1.0)
    c.polygon([(x, y + 0.44), (x + 0.38, y + 0.3), (x, y + 0.16)], fill=LIGHT, color="ink", width=0.6)
    robot(c, mid(START), 90)
    for k, ch in enumerate(CARDS):
        x = 0.1 + 0.73 * k
        c.rounded_rect(x, -1.05, x + 0.6, -0.3, 0.08, fill=LIGHT, color="ink", width=0.6)
        c.text((x + 0.3, -0.675), ch, size="normalsize")
