"""A10, Chapter 6, fig:grco-bar. The element [g|h|k] of the bar resolution as a path, and its four faces.

The program works in the free group on g, h, k with reduced words. It leaves out one corner of (1, g, gh, ghk) and
reads the arrows of the path that remains.
"""

from mhb.figlib import FULL, figure

ALT = ("Left: a path of three arrows g, h, k through four corners 1, g, g h and g h k. Right: four small copies of the "
       "path, each without one corner. Without the corner 1 the path has the arrows h and k and starts at g, with the "
       "sign plus. Without g the arrows are g h and k, with the sign minus. Without g h the arrows are g and h k, with "
       "the sign plus. Without the last corner the arrows are g and h, with the sign minus.")

CORNERS = ["", "g", "gh", "ghk"]


def step(a, b):
    assert b.startswith(a)
    return b[len(a):]


FACES = []
for i in range(4):
    rest = [w for j, w in enumerate(CORNERS) if j != i]
    FACES.append((rest[0], [step(a, b) for a, b in zip(rest, rest[1:])]))
assert FACES == [("g", ["h", "k"]), ("", ["gh", "k"]), ("", ["g", "hk"]), ("", ["g", "h"])]

P = [(0.0, 0.0), (0.45, 1.45), (2.1, 1.75), (3.0, 0.25)]
POS = ["below left", "above left", "above right", "below right"]


def draw(c, ox, oy, s, skip=None):
    q = [(ox + s * x, oy + s * y) for x, y in P]
    keep = [i for i in range(4) if i != skip]
    for a, b in zip(range(3), range(1, 4)):
        if skip in (a, b):
            c.segment(q[a], q[b], color="muted", width=0.5, dash="dashed")
    for a, b in zip(keep, keep[1:]):
        (x0, y0), (x1, y1) = q[a], q[b]
        f = 0.09 / ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        new = b - a == 2
        c.arrow((x0 + f * (x1 - x0), y0 + f * (y1 - y0)), (x1 - f * (x1 - x0), y1 - f * (y1 - y0)),
                color="accent" if new or skip is None else "ink", width=0.8)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        pos = {(0, 1): "left", (1, 2): "above", (2, 3): "right", (0, 2): "below right", (1, 3): "below left"}[a, b]
        c.label((mx, my), step(CORNERS[a], CORNERS[b]), pos=pos, size="" if skip is None else "footnotesize",
                color="accent" if new or skip is None else "ink")
    for i in range(4):
        c.point(q[i], (CORNERS[i] or "1") if skip is None else None, pos=POS[i], r=2.0,
                color="muted" if i == skip else "ink", hollow=i == skip)


@figure("a10-grco-bar", size=(FULL, 2.55), alt=ALT)
def bar(c):
    draw(c, 0.0, 1.35, 1.25)
    c.label((1.9, 0.55), "[g|h|k]", pos="center")
    for i, (start, arrows) in enumerate(FACES):
        ox, oy = 6.1 + 3.6 * (i % 2), 3.1 - 2.75 * (i // 2)
        draw(c, ox, oy, 0.78, skip=i)
        c.label((ox + 1.2, oy - 0.5), "+-"[i % 2] + r"\, " + start + "[" + "|".join(arrows) + "]", pos="center",
                size="footnotesize")
