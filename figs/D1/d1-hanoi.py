"""D1, Chapter 6, fig:rec-hanoi. The towers of Hanoi with three discs, solved in the seven moves of the recursion.

Each panel shows the three pegs after a move, with the number of the move under it. The method: the program builds
the moves by the recursion of the text (move the top two discs to the spare peg, move the largest disc, move the two
discs back on top of it), plays them on three stacks, and checks that each move takes the top disc of a peg and
puts it on an empty peg or on a larger disc. It checks that there are 2^3 - 1 = 7 moves and that the tower ends on
peg 3.
"""

from mhb.figlib import WIDE, figure, style, tint


def moves(n, a, b, c):
    """The moves that carry n discs from peg a to peg c, with b as the spare peg."""
    if n == 0:
        return []
    return moves(n - 1, a, c, b) + [(a, c)] + moves(n - 1, b, a, c)


MOVES = moves(3, 0, 1, 2)
assert len(MOVES) == 2 ** 3 - 1
STATES = [[[3, 2, 1], [], []]]
for a, c in MOVES:
    s = [list(p) for p in STATES[-1]]
    d = s[a].pop()
    assert not s[c] or s[c][-1] > d
    s[c].append(d)
    STATES.append(s)
assert STATES[-1] == [[], [], [3, 2, 1]]

PW, PH = 1.12, 0.72     # the size of a panel with its gap
PEG = 0.32              # between two pegs
DH = 0.075              # the height of a disc

ALT = ("Eight small panels in two rows of four. Each shows three pegs on a base. The first panel has three discs on "
       "the left peg; the next seven show the pegs after moves 1 to 7, and the last has the tower on the right peg.")


@figure("d1-hanoi", size=(WIDE, 1.9), alt=ALT)
def hanoi(c):
    for k, s in enumerate(STATES):
        r, q = divmod(k, 4)
        x0, y0 = q * PW, -r * PH
        c.segment((x0 - 0.04, y0), (x0 + 2 * PEG + 0.32, y0), color="ink", width=style.VECTOR)
        for j in range(3):
            px = x0 + 0.14 + j * PEG
            c.segment((px, y0), (px, y0 + 0.36), color="muted", width=style.VECTOR)
            for h, d in enumerate(s[j]):
                w = 0.045 + 0.04 * d
                c.rounded_rect(px - w, y0 + h * DH + 0.005, px + w, y0 + (h + 1) * DH, 0.02, color="ink",
                               width=style.CTRL, fill=tint("accent", 0.85 - 0.2 * d))
        if k == 0:
            name = "start"
        else:
            a, b = MOVES[k - 1]
            name = f"move {k}: peg {a + 1} to {b + 1}"
        c.text((x0 + 0.14 + PEG, y0 - 0.1), name, pos="center", size="footnotesize")
