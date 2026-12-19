"""S15, Chapter 5, fig:fac-plan.

A flow chart of the plan of Section 5: take out the common factor; count the terms; three boxes for two, three and
four terms with their methods; each new factor goes back to the count; check by expansion.
"""
from mhb.figlib import FULL, figure, style

# key: (x, y, width, height, first line, second line or None). The widths leave room for the longer vi labels.
BOXES = {
    "common": (0.0, 3.0, 1.7, 0.42, "1. common factor", None),
    "count": (0.0, 2.0, 1.8, 0.42, "2. count the terms", None),
    "two": (-2.3, 0.6, 1.9, 0.7, "two terms", "squares, cubes"),
    "three": (0.0, 0.6, 2.0, 0.7, "three terms", "square, pair, split"),
    "four": (2.3, 0.6, 1.9, 0.7, "four terms", "grouping"),
    "check": (0.0, -0.9, 2.4, 0.42, "4. check by expansion", None),
}
assert len(BOXES) == 6


def box(c, key, k):
    x, y, bw, bh, first, second = BOXES[key]
    w, h = bw / 2, bh / 2
    c.region([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="accent", k=k, edge=None)
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.08, color="accent", width=style.VECTOR)
    if second is None:
        c.text((x, y), first, size="footnotesize")
    else:
        c.text((x, y + 0.14), first, size="footnotesize")
        c.text((x, y - 0.16), second, size="scriptsize", color="muted")


def top(key):
    x, y, _, bh, _, _ = BOXES[key]
    return (x, y + bh / 2)


def bottom(key):
    x, y, _, bh, _, _ = BOXES[key]
    return (x, y - bh / 2)


@figure("s15-fac-plan", size=(FULL, 2.6), alt="A flow chart. A box common factor leads down to a box count the terms. From there three arrows lead to the boxes two terms: squares and cubes; three terms: square, pair, split; and four terms: grouping. A dashed arrow labelled each new factor leads from these boxes back up to count the terms, and arrows lead down to the box check by expansion.")
def plan(c):
    for key in BOXES:
        box(c, key, 0.75 if key in ("common", "check") else 0.92)
    c.path([bottom("common"), top("count")], arrow="->")
    for key in ("two", "three", "four"):
        c.path([bottom("count"), top(key)], arrow="->")
        x, y, _, bh, _, _ = BOXES[key]
        cx, cy, cw, ch, _, _ = BOXES["check"]
        c.path([(x, y - bh / 2), (cx + 0.25 * (x / 2.3) * cw, cy + ch / 2)], arrow="->")
    c.path([(-2.3 - 0.95, 0.6), (-3.7, 0.6), (-3.7, 2.0), (-0.9, 2.0)], arrow="->", color="muted", dash="dashed")
    c.text((-2.3, 2.0), "3. each new factor", pos="above", size="scriptsize", color="muted")
    c.text((0.0, 0.0), "nothing splits", pos="right", size="scriptsize", color="muted")
