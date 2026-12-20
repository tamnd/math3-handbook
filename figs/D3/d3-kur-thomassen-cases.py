"""D3, Chapter 12, fig:kur-thomassen-cases. Cases 2 and 3 of lem:kur-extend-embedding give Kuratowski subgraphs.

(a) Case 2: u_1, u_2, u_3 at 90, 210 and 330 degrees on the cycle C, with x and y inside, each joined to all three
and to each other. The three arcs of C between the u_i, the six edges to them and xy form a subdivision of K_5 with
the branch vertices x, y, u_1, u_2, u_3. (b) Case 3: y_1, x_i, y_2, x_j at 90, 180, 270 and 0 degrees (squares for
the neighbours of y, dots for those of x). The four arcs of C, the edges x x_i, x x_j, y y_1, y y_2 and xy form a
subdivision of K_{3,3} with the parts {x, y_1, y_2} and {y, x_i, x_j}. Each C also has small vertices of degree 2
between the branch vertices. The method: the program builds both subgraphs as graphs on the branch vertices, with
an arc of C between consecutive branch vertices, and checks that they are K_5 and K_{3,3}.
"""

import math
import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def on(a, r=1.0):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


# Case 2. The cycle C runs u_1, u_2, u_3 in this order.
K5 = {key(e) for e in [("u1", "u2"), ("u2", "u3"), ("u3", "u1"), ("x", "y")]
      + [(v, u) for v in "xy" for u in ("u1", "u2", "u3")]}
assert K5 == {key(e) for e in combinations(["x", "y", "u1", "u2", "u3"], 2)}
# Case 3. The cycle C runs y_1, x_i, y_2, x_j in this order.
RING = ["y1", "xi", "y2", "xj"]
K33 = {key((RING[i], RING[(i + 1) % 4])) for i in range(4)}
K33 |= {key(e) for e in [("x", "xi"), ("x", "xj"), ("y", "y1"), ("y", "y2"), ("x", "y")]}
assert K33 == {key(e) for e in product(["x", "y1", "y2"], ["y", "xi", "xj"])}

POS2 = {"u1": on(90), "u2": on(210), "u3": on(330), "x": (-0.4, 0.2), "y": (0.4, 0.2)}
POS3 = {"y1": on(90), "xi": on(180), "y2": on(270), "xj": on(0), "x": (-0.25, 0.25), "y": (0.25, -0.25)}
NAMES = {"u1": "u_1", "u2": "u_2", "u3": "u_3", "y1": "y_1", "y2": "y_2", "xi": "x_i", "xj": "x_j"}


def square(c, p, s=0.05):
    c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
              fill="ink", color="ink", width=style.CTRL)


ALT = ("Two panels, each a circle C with two vertices x and y inside it, all in bold. (a) Three vertices u 1, u 2, "
       "u 3 on the circle, each joined to both x and y, and x joined to y: a subdivision of K 5. (b) Four vertices "
       "on the circle in the order y 1, x i, y 2, x j; x is joined to x i and x j, y to y 1 and y 2, and x to y: a "
       "subdivision of K 3,3.")


@figure("d3-kur-thomassen-cases", size=(4.6, 2.2), panels=2, alt=ALT)
def cases(a, b):
    bold = dict(color="accent", width=style.CURVE * 1.4)
    for c, pos, sub, branch in ((a, POS2, K5, (90, 210, 330)), (b, POS3, K33, (90, 180, 270, 0))):
        c.circle((0.0, 0.0), 1.0, **bold)
        for u, v in sorted(sub):
            if u in ("x", "y") or v in ("x", "y"):
                edge(c, pos[u], pos[v], **bold)
        for t in range(0, 360, 30):
            if t not in branch:
                c.point(on(t), r=1.6)
        c.label(on(-135, 1.0), "C", pos=-135)
        c.point(pos["x"], "x", pos="left" if c is a else "above", r=2.4)
        c.point(pos["y"], "y", pos="right" if c is a else "below", r=2.4)
    for v in ("u1", "u2", "u3"):
        a.point(POS2[v], NAMES[v], pos=math.degrees(math.atan2(POS2[v][1], POS2[v][0])), r=2.4)
    for v in ("xi", "xj"):
        b.point(POS3[v], NAMES[v], pos=math.degrees(math.atan2(POS3[v][1], POS3[v][0])), r=2.4)
    for v in ("y1", "y2"):
        square(b, POS3[v])
        b.label(POS3[v], NAMES[v], pos=math.degrees(math.atan2(POS3[v][1], POS3[v][0])), gap=4.0)
