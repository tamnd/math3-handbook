"""D7, Chapter 12, fig:hcon-graph-algorithm. The algorithm of Kleitman and Winston on the cycle with 8 vertices, with the limit
R = 4 and the independent set {1, 4, 7}. Checked: the states are computed by the algorithm; the questions are on 1 and 4, both
answers are yes, and then 6 and 7 are open."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

V = range(1, 9)
R, I = 4, {1, 4, 7}
NEAR = {v: {v % 8 + 1, (v - 2) % 8 + 1} for v in V}
assert not any(NEAR[v] & I for v in I)


def states():
    chosen, still = set(), set(V)
    asked, result = [], []
    while len(still) > R:
        v = max(sorted(still), key=lambda u: len(NEAR[u] & still))
        asked.append(v)
        still = still - {v}
        if v in I:
            chosen = chosen | {v}
            still = still - NEAR[v]
        result.append((chosen, still))
    return asked, result


ASKED, STATES = states()
assert ASKED == [1, 4] and STATES == [({1}, {3, 4, 5, 6, 7}), ({1, 4}, {6, 7})]
AT = {v: (math.sin(math.pi * (v - 1) / 4), math.cos(math.pi * (v - 1) / 4)) for v in V}

ALT = ("Three cycles with eight vertices, with 1 above and the numbers clockwise. On the left 1 is a filled square, 2 and 8 have "
       "crosses, 4 and 7 are open squares, and 3, 5 and 6 are open circles. In the middle 1 and 4 are filled squares, 2, 3, 5 and "
       "8 have crosses, 6 is an open circle and 7 is an open square. On the right 1, 4, 6 and 7 are in a gray region, and the "
       "other vertices are small points.")


def square(c, p, s, fill):
    x, y = p
    c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill=fill, color="accent", width=style.VECTOR,
              layer=4)


def edges(c, on):
    for v in V:
        w = v % 8 + 1
        live = v in on and w in on
        c.polyline([AT[v], AT[w]], color="ink" if live else "light", width=style.VECTOR if live else style.CTRL)


def names(c):
    for v in V:
        x, y = AT[v]
        c.label((1.32 * x, 1.32 * y), str(v), pos="center", size="footnotesize")


@figure("d7-hcon-graph-algorithm", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def draw(p, q, r):
    for c, (chosen, still) in zip((p, q), STATES):
        edges(c, still)
        for v in V:
            x, y = AT[v]
            if v in chosen:
                square(c, AT[v], 0.12, "accent")
            elif v not in still:
                for s in (1, -1):
                    c.polyline([(x - 0.1, y - 0.1 * s), (x + 0.1, y + 0.1 * s)], color="muted", width=style.CURVE, layer=4)
            elif v in I:
                square(c, AT[v], 0.085, "white")
            else:
                c.point(AT[v], color="ink", hollow=True, r=2.4)
        names(c)
    edges(r, set())
    chosen, still = STATES[-1]
    for v in V:
        x, y = AT[v]
        if v in chosen | still:
            r.region([(x + 0.21 * math.cos(t / 20 * math.pi), y + 0.21 * math.sin(t / 20 * math.pi)) for t in range(40)],
                     color="grey", k=0.7)
        if v in chosen:
            square(r, AT[v], 0.12, "accent")
        elif v in still and v in I:
            square(r, AT[v], 0.085, "white")
        elif v in still:
            r.point(AT[v], color="ink", hollow=True, r=2.4)
        else:
            r.point(AT[v], color="muted", r=1.2)
    names(r)
    p.label((0, -1.75), r"\text{after the question on } 1", pos="center", size="footnotesize")
    q.label((0, -1.75), r"\text{after the question on } 4", pos="center", size="footnotesize")
    r.label((0, -1.75), r"\text{the container}", pos="center", size="footnotesize")
