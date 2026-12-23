"""F9, Chapter 3, fig:gchl-implications. What follows from V = L, with the section of each proof."""

from mhb.figlib import FULL, figure, tint

# name: (x, y, half width, TeX or words, is it math)
NODES = {
    "VL": (0.7, 1.5, 0.7, r"\mathbf{V} = \mathbf{L}", True),
    "GCH": (3.6, 2.6, 0.6, "GCH", False),
    "D": (3.6, 0.4, 0.45, None, None),             # the diamond sign is drawn
    "CH": (6.2, 1.5, 0.5, "CH", False),
    "P": (9.3, 1.5, 0.95, r"2^{\aleph_0} < 2^{\aleph_1}", True),
    "S": (9.1, 0.1, 1.15, "a Suslin tree", False),
}
ARROWS = [("VL", "GCH", "3.4", "above left"), ("VL", "D", "3.6", "below left"), ("GCH", "CH", "3.4", "above right"),
          ("D", "CH", "3.6", "above left"), ("CH", "P", "3.6", "above"), ("D", "S", "3.7", "below")]
H = 0.34
assert all(NODES[a][0] < NODES[b][0] for a, b, _, _ in ARROWS)      # each arrow goes to the right, to a weaker statement

ALT = ("Six boxes joined by arrows from left to right. V = L leads to GCH and to the diamond principle, both lead to CH, "
       "and CH leads to the statement that 2 to the aleph_0 is less than 2 to the aleph_1. The diamond principle also "
       "leads to a Suslin tree. Each arrow has the number of a section: 3.4 from V = L to GCH and from GCH to CH, 3.7 to "
       "the Suslin tree, and 3.6 for the other three.")


def leave(a, b):                               # the point where the segment from the centre of a to that of b leaves a
    (x, y, w, *_), (u, v, *_) = NODES[a], NODES[b]
    dx, dy = u - x, v - y
    t = min(w / abs(dx) if dx else 9, H / abs(dy) if dy else 9)
    return x + t * dx, y + t * dy


@figure("f9-gchl-implications", size=(FULL * 0.95, 1.85), alt=ALT)
def implications(c):
    for name, (x, y, w, s, is_math) in NODES.items():
        c.polygon([(x - w, y - H), (x + w, y - H), (x + w, y + H), (x - w, y + H)], width=0.8,
                  color="accent" if name == "VL" else "ink", fill=tint("accent", 0.85) if name == "VL" else None)
        if s is None:
            c.polygon([(x - 0.13, y), (x, y - 0.17), (x + 0.13, y), (x, y + 0.17)], width=0.7)
            continue
        (c.label if is_math else c.text)((x, y), s, pos="center", size="footnotesize")
    for a, b, where, pos in ARROWS:
        p, q = leave(a, b), leave(b, a)
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        e = 0.08 / d
        p, q = (p[0] + e * (q[0] - p[0]), p[1] + e * (q[1] - p[1])), (q[0] - e * (q[0] - p[0]), q[1] - e * (q[1] - p[1]))
        c.arrow(p, q, color="ink", width=0.9)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), where, pos=pos, size="scriptsize", gap=3)
