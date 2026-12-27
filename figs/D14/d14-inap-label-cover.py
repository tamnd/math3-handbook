"""D14, Chapter 12, fig:inap-label-cover. Two small games and their functions from labels to labels."""

from itertools import product

from mhb.figlib import FULL, figure

FIRST = [("u_1", "v", (0,)), ("u_2", "v", (1,))]
SECOND = [("u_1", "v_1", (0, 1)), ("u_1", "v_2", (0, 1)), ("u_2", "v_1", (0, 1)), ("u_2", "v_2", (1, 0))]


def value(game):
    left, right = sorted({u for u, _, _ in game}), sorted({v for _, v, _ in game})
    best = 0
    for a in product(range(len(game[0][2])), repeat=len(left)):
        for b in product((0, 1), repeat=len(right)):
            best = max(best, sum(f[a[left.index(u)]] == b[right.index(v)] for u, v, f in game))
    return best


assert value(FIRST) == 1 and value(SECOND) == 3

ALT = ("Left: a graph with the points u1 and u2 on the left and v on the right, joined by two edges. Beside it are two "
       "small pictures, one for each edge. In the first an arrow goes from the label 0 to the label 0, in the second "
       "an arrow goes from 0 to 1. Right: a graph with u1 and u2 on the left and v1 and v2 on the right, and all four "
       "edges. Beside it are four small pictures. In three of them the arrows go from 0 to 0 and from 1 to 1. In the "
       "picture for the edge u2 v2, which is coloured, the arrows cross.")


def small(c, x, y, u, v, f):
    odd = f == (1, 0)
    color = "accent" if odd else "ink"
    lines = {0: y + 0.62, 1: y}
    for a, b in enumerate(f):
        c.arrow((x + 0.28, lines[a]), (x + 1.12, lines[b]), color=color, width=0.9)
    for a in range(len(f)):
        c.label((x + 0.1, lines[a]), str(a), pos="center", size="footnotesize")
    for b in (0, 1):
        c.label((x + 1.3, lines[b]), str(b), pos="center", size="footnotesize")
    c.label((x + 0.7, y + 1.0), f"{u} {v}", pos="center", size="footnotesize", color=color)


@figure("d14-inap-label-cover", size=(FULL, 1.75), alt=ALT)
def label_cover(c):
    a = {"u_1": (0, 2.4), "u_2": (0, 0.6), "v": (1.6, 1.5)}
    b = {"u_1": (6.2, 2.4), "u_2": (6.2, 0.6), "v_1": (8.0, 2.4), "v_2": (8.0, 0.6)}
    for game, place in ((FIRST, a), (SECOND, b)):
        for u, v, f in game:
            c.segment(place[u], place[v], color="accent" if f == (1, 0) else "ink", width=1.6 if f == (1, 0) else 0.9)
        for name, p in place.items():
            c.point(p, r=2.6)
            c.label(p, name, pos="left" if name[0] == "u" else "right", size="small", gap=5)
    for k, (u, v, f) in enumerate(FIRST):
        small(c, 2.75, 1.75 - 1.75 * k, u, v, f)
    for k, (u, v, f) in enumerate(SECOND):
        small(c, 9.4 + 2.1 * (k % 2), 1.75 - 1.75 * (k // 2), u, v, f)
