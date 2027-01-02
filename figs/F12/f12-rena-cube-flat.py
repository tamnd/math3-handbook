"""F12, Chapter 7, fig:rena-cube-flat. The cube of fig:rena-cube in two layers, for x = 2 and v = sqrt(3) - 1. The
front layer has the depth x and the back layer the depth v. Each layer is a square of side u = x + v, cut at x and v,
and each cell shows the volume of its box: x^3 = 8, x^2 v = 2.928 twice and x v^2 = 1.072 in front, x^2 v, x v^2
twice and v^3 = 0.392 at the back. The program checks the eight volumes and that they add up to u^3 = 20.392."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

x = 2.0
v = math.sqrt(3) - 1
u = x + v
LAYERS = [("front layer, depth $x$", x), ("back layer, depth $v$", v)]
EDGES = [(0.0, x), (x, u)]           # the cuts of each side of a layer
COLOR = {3: "series1", 2: "series2", 1: "series3", 0: "series4"}   # by the number of edges x of a box
NAMES = {3: "x^3", 2: "x^2v", 1: "xv^2", 0: "v^3"}

cells = []
for depth_name, depth in LAYERS:
    for a0, a1 in EDGES:
        for b0, b1 in EDGES:
            n_x = sum(1 for s in (a1 - a0, b1 - b0, depth) if math.isclose(s, x))
            cells.append((depth, a0, a1, b0, b1, n_x, (a1 - a0) * (b1 - b0) * depth))
assert math.isclose(sum(c[-1] for c in cells), u ** 3) and math.isclose(u ** 3, 20.392304845413264)
for c in cells:
    assert math.isclose(c[-1], x ** c[5] * v ** (3 - c[5]))
assert sorted(c[5] for c in cells) == [0, 1, 1, 1, 2, 2, 2, 3]
assert f"{x ** 2 * v:.3f}" == "2.928" and f"{x * v ** 2:.3f}" == "1.072" and f"{v ** 3:.3f}" == "0.392"

ALT = ("Two squares side by side, each of side u and each cut by a vertical and a horizontal line at x and v. The "
       "left square is the front layer of depth x: its cells hold x^3 = 8, x^2 v = 2.928 twice and x v^2 = 1.072. "
       "The right square is the back layer of depth v: its cells hold x^2 v = 2.928, x v^2 = 1.072 twice and "
       "v^3 = 0.392. The sides are marked x and v.")


@figure("f12-rena-cube-flat", size=(5.0, 2.6), panels=2, alt=ALT)
def draw(c1, c2):
    for c, (name, depth) in zip((c1, c2), LAYERS):
        c.caption = name
        for d, a0, a1, b0, b1, n_x, vol in cells:
            if d != depth:
                continue
            c.region([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], color=COLOR[n_x], k=0.75, edge="ink",
                     width=style.VECTOR)
            m = ((a0 + a1) / 2, (b0 + b1) / 2)
            c.label((m[0], m[1] + 0.12), NAMES[n_x], pos="center", size="footnotesize")
            c.label((m[0], m[1] - 0.14), f"{vol:.3f}".rstrip("0").rstrip("."), pos="center", size="footnotesize")
        for a0, a1 in EDGES:
            name_ = "x" if math.isclose(a1 - a0, x) else "v"
            c.label(((a0 + a1) / 2, 0.0), name_, pos="below")
            c.label((0.0, (a0 + a1) / 2), name_, pos="left")
