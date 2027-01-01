"""C21, Chapter 5, fig:exgm-opening. The entry game and its backward induction.

The entrant chooses Out, with the payoffs (0, 2), or In. After In the incumbent chooses F, with (-1, -1), or A, with
(1, 1). Payoffs are (entrant, incumbent). The program solves the tree from the leaves upward and checks the text: the
incumbent chooses A, since 1 > -1, and then the entrant chooses In, since 1 > 0. These two moves are the thick edges.
"""

from mhb.figlib import figure

# A node is (player, [(move, child), ...]); a leaf is a tuple of payoffs (entrant, incumbent).
TREE = (0, [("Out", (0, 2)), ("In", (1, [("F", (-1, -1)), ("A", (1, 1))]))])


def solve(node, path=()):
    """The backward induction value of the node and the set of chosen moves, each move as its path of moves."""
    if not isinstance(node[1], list):
        return node, set()
    player, moves = node
    best, chosen = None, set()
    for move, child in moves:
        value, sub = solve(child, path + (move,))
        chosen |= sub
        if best is None or value[player] > best[1][player]:
            best = (move, value)
    chosen.add(path + (best[0],))
    return best[1], chosen


VALUE, CHOSEN = solve(TREE)
assert VALUE == (1, 1)
assert CHOSEN == {("In",), ("In", "A")}

TEX = {"Out": r"\mathrm{Out}", "In": r"\mathrm{In}", "F": "F", "A": "A"}

POS = {(): (0.0, 2.0), ("Out",): (-1.0, 1.0), ("In",): (1.0, 1.0), ("In", "F"): (0.35, 0.0),
       ("In", "A"): (1.65, 0.0)}

ALT = ("A game tree. At the top node the entrant chooses Out, which leads down to the left to the payoffs 0, 2, or "
       "In, which leads down to the right to a node of the incumbent. There the incumbent chooses F, with the "
       "payoffs minus 1, minus 1, or A, with the payoffs 1, 1. The edges In and A are thick and in the accent "
       "color.")


@figure("c21-exgm-opening", size=(3.2, 2.0), aspect="auto", alt=ALT)
def opening(p):
    p.view(-1.7, 2.6, -0.45, 2.3)
    for path, (x, y) in POS.items():
        if path:
            a, b = POS[path[:-1]], (x, y)
            thick = path in CHOSEN
            p.segment(a, b, color="accent" if thick else "ink", width=1.8 if thick else 0.8)
            side = "left" if x < a[0] else "right"
            p.label(((a[0] + x) / 2, (a[1] + y) / 2), TEX[path[-1]], pos="above " + side, gap=2)
    for path in ((), ("In",)):
        p.point(POS[path])
    p.text(POS[()], "entrant", pos="above", gap=4)
    p.text(POS[("In",)], "incumbent", pos="right", gap=5)
    for path, pay in ((("Out",), (0, 2)), (("In", "F"), (-1, -1)), (("In", "A"), (1, 1))):
        p.label(POS[path], f"({pay[0]}, {pay[1]})", pos="below", gap=3)
