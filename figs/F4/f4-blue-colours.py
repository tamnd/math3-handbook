"""F4, Chapter 10, fig:blue-colours. The four states of a node of a blueprint, in the colours of this chapter.

Proved: teal fill. Ready (not proved, each node that it uses is proved): blue. Stated (not ready, but the statement is
in Lean): teal outline. Waits: grey. Each box shows a node in its state, with two nodes that it uses below it, in the
states that put it there.
"""

from mhb.figlib import FULL, figure, style, tint

LOOK = {"P": dict(color="series3", fill=tint("series3", 0.55)), "S": dict(color="series3", fill="white"),
        "R": dict(color="series1", fill=tint("series1", 0.55)), "W": dict(color="muted", fill=tint("muted", 0.8))}
# (state, title, line 1, line 2, the states of the two nodes that it uses)
BOXES = [
    ("W", "waits", "a node that it uses", "is not proved", "PW"),
    ("R", "ready", "all nodes that it uses", "are proved", "PP"),
    ("S", "stated", "statement in Lean,", "not ready", "PS"),
    ("P", "proved", "proof in Lean", "", "PP"),
]
for s, _, _, _, below in BOXES:
    assert s != "R" or below == "PP"
    assert s not in "SW" or below != "PP"

ALT = ("Four boxes in a row. Each holds a small node above two nodes that it uses. Waits: a grey node above one "
       "teal node and one grey node. Ready: a blue node above two teal nodes. Stated: a node with a teal outline "
       "above a teal node and an outlined node. Proved: a teal node above two teal nodes.")


def node(c, p, s, r=0.17):
    c.circle(p, r, width=style.CTRL, **LOOK[s])


@figure("f4-blue-colours", size=(FULL, 1.5), alt=ALT)
def colours(c):
    for i, (s, title, l1, l2, below) in enumerate(BOXES):
        x = 2.6 * i
        c.rounded_rect(x - 1.15, -1.55, x + 1.15, 1.25, 0.12, color="light", width=style.CTRL)
        top, a, b = (x, 0.75), (x - 0.5, -0.05), (x + 0.5, -0.05)
        for q in (a, b):
            dx, dy = top[0] - q[0], top[1] - q[1]
            d = (dx * dx + dy * dy) ** 0.5
            c.arrow((q[0] + 0.15 * dx / d, q[1] + 0.15 * dy / d), (top[0] - 0.19 * dx / d, top[1] - 0.19 * dy / d),
                    color="muted", width=style.CTRL)
        for q, t in ((a, below[0]), (b, below[1])):
            node(c, q, t, 0.13)
        node(c, top, s)
        c.text((x, -0.55), r"\textbf{" + title + "}", size="footnotesize")
        c.text((x, -0.95), l1, size="scriptsize")
        if l2:
            c.text((x, -1.25), l2, size="scriptsize")
