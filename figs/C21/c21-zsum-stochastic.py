"""C21, Chapter 2, fig:zsum-stochastic. The quitting game, a stochastic game with three states.

In the state play, the pair (Quit, Left) pays 1 and leads to win, (Quit, Right) pays 0 and leads to lose, and the
pairs (Stay, Left) and (Stay, Right) pay 0 and 1 and stay in play. The state win pays 1 at each stage and lose pays 0,
and neither is ever left. The program checks the fixed point of the text for several discount factors delta: with
w(win) = 1/(1 - delta), w(lose) = 0 and w = 1/(2(1 - delta)), the matrix game of play has the value w, with the
equalizing strategies x = ((1 - delta)/(2 - delta), 1/(2 - delta)) and y = (1/2, 1/2).
"""

from fractions import Fraction as F

from mhb.figlib import figure

for delta in (F(1, 2), F(2, 3), F(9, 10), F(99, 100)):
    win, lose = 1 / (1 - delta), F(0)
    w = 1 / (2 * (1 - delta))
    M = [[1 + delta * win, 0 + delta * lose], [0 + delta * w, 1 + delta * w]]
    x = [(1 - delta) / (2 - delta), 1 / (2 - delta)]
    y = [F(1, 2), F(1, 2)]
    assert all(x[0] * M[0][j] + x[1] * M[1][j] == w for j in range(2))
    assert all(M[i][0] * y[0] + M[i][1] * y[1] == w for i in range(2))

BOX = {"play": (1.0, 1.5), "win": (4.0, 2.55), "lose": (4.0, 0.45)}
HW, HH = 0.5, 0.27

ALT = ("Three rounded boxes: play on the left, win at the upper right and lose at the lower right. An arrow from "
       "play to win is labeled Quit, Left: 1, and an arrow from play to lose is labeled Quit, Right: 0. A loop on "
       "play is labeled Stay: 0 or 1. A loop on win is labeled 1, and a loop on lose is labeled 0.")


def loop(p, c, r, a0, a1):
    """A loop with an arrow head on the circle (c, r) from a0 to a1 degrees, counterclockwise."""
    p.arc(c, r, a0, a1, color="ink", width=0.8, arrow="->")


@figure("c21-zsum-stochastic", size=(4.25, 2.0), alt=ALT)
def stochastic(p):
    p.view(-0.6, 5.3, -0.05, 3.05)
    for name, (cx, cy) in BOX.items():
        p.rounded_rect(cx - HW, cy - HH, cx + HW, cy + HH, 0.12, color="accent" if name == "play" else "ink",
                       width=0.9)
        p.text((cx, cy), name)
    (px, py), (wx, wy), (lx, ly) = BOX["play"], BOX["win"], BOX["lose"]
    p.arrow((px + HW + 0.05, py + 0.12), (wx - HW - 0.08, wy - 0.08), color="ink", width=0.8)
    p.arrow((px + HW + 0.05, py - 0.12), (lx - HW - 0.08, ly + 0.08), color="ink", width=0.8)
    p.text((2.55, 2.25), r"Quit, Left: $1$", pos="above left", size="footnotesize")
    p.text((2.55, 0.75), r"Quit, Right: $0$", pos="below left", size="footnotesize")
    loop(p, (px, py + HH + 0.22), 0.25, -40, 220)
    p.text((px - 0.27, py + HH + 0.22), r"Stay: $0$ or $1$", pos="left", size="footnotesize")
    for (cx, cy), pay in (((wx, wy), "1"), ((lx, ly), "0")):
        loop(p, (cx + HW + 0.2, cy), 0.25, 220, 140)
        p.label((cx + HW + 0.45, cy), pay, pos="right", gap=2, size="footnotesize")
