"""C21, Chapter 5, fig:exgm-centipede. The centipede game of McKelvey and Palfrey with six moves.

The pot starts with 40 and 10 cents and doubles at each pass. At move k the mover can take the larger part, 40 2^(k-1)
cents, and leave the smaller part, 10 2^(k-1), to the other player; player 1 moves at the odd moves. If both pass at
all six moves, player 1 gets 2560 and player 2 gets 640. The program builds the payoffs from this rule, checks them
against the list in ex:exgm-centipede, and solves the game from the last move backward: each mover takes, so the
down edges are thick. At each leaf the payoff of player 1 is above the payoff of player 2.
"""

from mhb.figlib import figure

N = 6
TAKE = []
for k in range(1, N + 1):
    big, small = 40 * 2 ** (k - 1), 10 * 2 ** (k - 1)
    TAKE.append((big, small) if k % 2 == 1 else (small, big))
END = (2560, 640)
assert TAKE == [(40, 10), (20, 80), (160, 40), (80, 320), (640, 160), (320, 1280)]

# Backward induction: the value after move k is the value of move k + 1, and END after move 6.
value, MOVES = END, []
for k in range(N, 0, -1):
    mover = (k - 1) % 2
    if TAKE[k - 1][mover] > value[mover]:
        value = TAKE[k - 1]
        MOVES.append("take")
    else:
        MOVES.append("pass")
assert MOVES == ["take"] * N and value == (40, 10)

ALT = ("Six nodes in a row, with the players 1 and 2 in turn, starting with player 1. From each node an edge goes "
       "down to a leaf, take, and an edge goes right to the next node, pass. The leaves give the payoffs 40 and 10, "
       "20 and 80, 160 and 40, 80 and 320, 640 and 160, 320 and 1280, and after the last pass 2560 and 640. All "
       "down edges are thick and in the accent color.")


@figure("c21-exgm-centipede", size=(4.0, 1.35), aspect="auto", alt=ALT)
def centipede(p):
    p.view(-0.45, 6.75, -0.62, 1.32)
    for k in range(N):
        p.segment((k, 1), (k + 1, 1), color="ink", width=0.8)
        p.segment((k, 1), (k, 0), color="accent", width=1.8)
    for k in range(N):
        p.point((k, 1))
        p.label((k, 1), str(k % 2 + 1), pos="above", gap=3)
    for k in range(N):
        a, b = TAKE[k]
        p.label((k, 0), str(a), pos="below", gap=2, size="footnotesize")
        p.label((k, -0.24), str(b), pos="below", gap=2, size="footnotesize")
    p.label((N, 1.12), str(END[0]), pos="right", gap=2, size="footnotesize")
    p.label((N, 0.88), str(END[1]), pos="right", gap=2, size="footnotesize")
    p.text((0, 0.5), "take", pos="left", gap=3, size="footnotesize")
    p.text((0.5, 1), "pass", pos="above", gap=2, size="footnotesize")
