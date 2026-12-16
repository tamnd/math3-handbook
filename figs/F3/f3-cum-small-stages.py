"""F3, Chapter 10, fig:cum-small-stages. The members of V_1, V_2 and V_3 as trees.

A set with Ackermann code c is a node whose children are the sets with the codes of the bits of c. Each stage holds
the trees of the stage before it, and its new trees are in colour.
"""

from mhb.figlib import FULL, figure, tint


def members(c):
    return [i for i in range(c.bit_length()) if c >> i & 1]


def width(c):
    return max(1.0, sum(width(m) for m in members(c)))


STAGES = [[0], [0, 1], [0, 1, 2, 3]]
NEW = [{0}, {1}, {2, 3}]
DY = 0.55
assert all(set(s) == set(range(len(s))) for s in STAGES)

ALT = ("Three boxes labelled V_1, V_2 and V_3. Each holds small trees, one tree for each member. V_1 holds one node, "
       "the empty set. V_2 holds that node and a root with one child. V_3 holds these two and, in colour, a chain of "
       "three nodes and a root with two children, one of which has a child of its own.")


@figure("f3-cum-small-stages", size=(FULL * 0.9, 1.9), alt=ALT)
def small_stages(c):
    def draw(code, x, y, col):
        c.point((x, y), r=1.8, color=col)
        ms = members(code)
        left = x - sum(width(m) for m in ms) / 2
        for m in ms:
            w = width(m)
            cx = left + w / 2
            c.segment((x, y), (cx, y - DY), color=col, width=0.6)
            draw(m, cx, y - DY, col)
            left += w

    x0 = 0.0
    for k, (stage, new) in enumerate(zip(STAGES, NEW)):
        total = sum(width(m) for m in stage) + 0.6 * (len(stage) - 1)
        c.rounded_rect(x0 - 0.5, -1.45, x0 + total - 0.5, 0.45, 0.12, color="muted", width=0.5,
                       fill=tint("accent", 0.97))
        c.label((x0 + total / 2 - 0.5, 0.45), rf"V_{k + 1}", pos="above", size="footnotesize")
        x = x0
        for m in stage:
            w = width(m)
            draw(m, x + w / 2 - 0.5, 0.1, "accent" if m in new else "ink")
            x += w + 0.6
        x0 += total + 0.8
