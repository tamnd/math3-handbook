"""D1, Chapter 14, fig:k6-coloring. The party problem on one coloring of K6.

(a) A coloring of the 15 edges of K6 in red (solid) and blue (dashed). (b) The proof of thm:r33 at the top vertex v:
its red edges go to a, b and c, and the triangle abc is blue. The method: the program stores the coloring, checks
that v has exactly three red edges and that abc is blue, and lists all monochromatic triangles; the coloring has
some, as the theorem says. Red is series 5 and blue is series 1, and the dash pattern separates them in grey print.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

RED, BLUE = "series5", "series1"
NAMES = ["v", "x", "a", "b", "c", "y"]                       # around the hexagon, v at the top
POS = {n: (math.cos(math.radians(90 - 60 * i)), math.sin(math.radians(90 - 60 * i))) for i, n in enumerate(NAMES)}
RED_EDGES = {("v", "a"), ("v", "b"), ("v", "c"), ("x", "a"), ("x", "c"), ("x", "y"), ("a", "y"), ("c", "y")}
EDGES = list(combinations(NAMES, 2))


def color(u, w):
    return "red" if (u, w) in RED_EDGES or (w, u) in RED_EDGES else "blue"


assert all((u, w) in EDGES or (w, u) in EDGES for u, w in RED_EDGES)
assert [w for w in NAMES if w != "v" and color("v", w) == "red"] == ["a", "b", "c"]
assert all(color(u, w) == "blue" for u, w in combinations("abc", 2))
MONO = [t for t in combinations(NAMES, 3) if len({color(u, w) for u, w in combinations(t, 2)}) == 1]
assert ("a", "b", "c") in MONO, MONO

ALT = ("Two drawings of six points on a hexagon, v at the top, then x, a, b, c, y clockwise. (a) All 15 edges, "
       "8 red and solid, 7 blue and dashed. (b) The same points: the red edges from v to a, b and c are drawn "
       "thick, the triangle a, b, c is drawn thick and blue, and the other edges are thin and grey.")


def draw_edge(cv, u, w, width=0.8, grey=False):
    c = color(u, w)
    if grey:
        cv.segment(POS[u], POS[w], color="light", width=0.5)
    else:
        cv.segment(POS[u], POS[w], color=RED if c == "red" else BLUE, width=width,
                   dash="solid" if c == "red" else "dashed")


@figure("d1-k6-coloring", size=(FULL, 2.3), panels=2, alt=ALT)
def k6(a, b):
    for u, w in EDGES:
        draw_edge(a, u, w)
    for u, w in EDGES:
        key = {u, w}
        if "v" in key and key & {"a", "b", "c"} or key <= {"a", "b", "c"}:
            draw_edge(b, u, w, width=1.6)
        else:
            draw_edge(b, u, w, grey=True)
    for cv in (a, b):
        for n, p in POS.items():
            cv.point(p, r=2.2)
            ang = math.degrees(math.atan2(p[1], p[0]))
            cv.label(p, n, pos=ang, size="small")
    a.caption = "a coloring of $K_6$"
    b.caption = "the proof at $v$"
