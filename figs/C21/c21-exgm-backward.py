"""C21, Chapter 5, fig:exgm-backward. Backward induction in a game of three moves.

Player 1 chooses L or R. After L, player 2 chooses a, with the payoffs (2, 1), or b, with (0, 0). After R, player 2
chooses c, with (1, 3), or d. After (R, d), player 1 chooses x, with (3, 1), or y, with (0, 2). The program solves
the tree from the leaves upward and checks the text of ex:exgm-depth-three: the values are (3, 1) at (R, d), (1, 3)
at (R), (2, 1) at (L) and at the root, the chosen moves are L and x for player 1 and a and c for player 2, and the
play goes along L and a.
"""

from mhb.figlib import figure

# A node is (player, [(move, child), ...]) with the players 0 and 1; a leaf is a tuple of payoffs.
TREE = (0, [("L", (1, [("a", (2, 1)), ("b", (0, 0))])),
            ("R", (1, [("c", (1, 3)), ("d", (0, [("x", (3, 1)), ("y", (0, 2))]))]))])


def solve(node, path=(), values=None):
    """The backward induction value of the node, the chosen moves as paths, and the value of each inner node."""
    values = {} if values is None else values
    if not isinstance(node[1], list):
        return node, set(), values
    player, moves = node
    best, chosen = None, set()
    for move, child in moves:
        value, sub, _ = solve(child, path + (move,), values)
        chosen |= sub
        if best is None or value[player] > best[1][player]:
            best = (move, value)
    chosen.add(path + (best[0],))
    values[path] = best[1]
    return best[1], chosen, values


VALUE, CHOSEN, VALUES = solve(TREE)
assert VALUES == {("R", "d"): (3, 1), ("R",): (1, 3), ("L",): (2, 1), (): (2, 1)}
assert CHOSEN == {("L",), ("L", "a"), ("R", "c"), ("R", "d", "x")}

POS = {(): (0.0, 3.0), ("L",): (-1.5, 2.0), ("R",): (1.5, 2.0), ("L", "a"): (-2.2, 1.0), ("L", "b"): (-0.8, 1.0),
       ("R", "c"): (0.8, 1.0), ("R", "d"): (2.2, 1.0), ("R", "d", "x"): (1.5, 0.0), ("R", "d", "y"): (2.9, 0.0)}
LEAVES = {("L", "a"): (2, 1), ("L", "b"): (0, 0), ("R", "c"): (1, 3), ("R", "d", "x"): (3, 1),
          ("R", "d", "y"): (0, 2)}
PLAYER = {(): 1, ("L",): 2, ("R",): 2, ("R", "d"): 1}

ALT = ("A game tree with values at the nodes. At the top node player 1 chooses L or R; both lead to nodes of player "
       "2. After L, player 2 chooses a, with the payoffs 2, 1, or b, with 0, 0. After R, player 2 chooses c, with "
       "1, 3, or d, which leads to a node of player 1, where x gives 3, 1 and y gives 0, 2. The values are 3, 1 at "
       "the last node of player 1, 1, 3 after R, and 2, 1 after L and at the top. The edges L, a, c and x are "
       "thick and in the accent color.")


def pair(v):
    return f"({v[0]}, {v[1]})"


@figure("c21-exgm-backward", size=(3.5, 2.4), aspect="auto", alt=ALT)
def backward(p):
    p.view(-2.75, 3.45, -0.45, 3.35)
    for path, (x, y) in POS.items():
        if path:
            a = POS[path[:-1]]
            thick = path in CHOSEN
            p.segment(a, (x, y), color="accent" if thick else "ink", width=1.8 if thick else 0.8)
            side = "left" if x < a[0] else "right"
            p.label(((a[0] + x) / 2, (a[1] + y) / 2), path[-1], pos="above " + side, gap=1.5)
    for path, who in PLAYER.items():
        x, y = POS[path]
        p.point((x, y))
        p.label((x, y), str(who), pos="above", gap=3)
        p.label((x, y), pair(VALUES[path]), pos="right" if path == ("R", "d") else ("above left" if path == () else "left"), color="accent",
                gap=4, size="footnotesize")
    for path, pay in LEAVES.items():
        p.label(POS[path], pair(pay), pos="below", gap=3)
