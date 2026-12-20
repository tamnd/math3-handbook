"""F3, Chapter 10, fig:cum-transitive-closure. A set as a tree, and its transitive closure.

x = {{{0}}, 2} with 2 = {0, {0}}. The tree repeats equal sets at different places; the transitive closure collects
the nodes below the root, each set once: TC(x) = {{{0}}, 2, {0}, 0}.
"""

from mhb.figlib import FULL, figure


def members(c):
    return [i for i in range(c.bit_length()) if c >> i & 1]


def tc(x):
    t, todo = x, members(x)
    while todo:
        y = todo.pop()
        for z in members(y):
            if not t >> z & 1:
                t |= 1 << z
                todo.append(z)
    return t


X = (1 << 2) | (1 << 3)
assert members(tc(X)) == [0, 1, 2, 3]
NAMES = {0: r"\emptyset", 1: r"\{\emptyset\}", 2: r"\{\{\emptyset\}\}", 3: "2"}
DY = 0.8

ALT = ("On the left, a tree with the root x at the top. Its two children are {{empty}} and 2. Below {{empty}} hangs "
       "{empty} and below that the empty set; below 2 hang the empty set and {empty}, which has the empty set below "
       "it. All nodes below the root are in colour. On the right, the text TC(x) = {{{empty}}, 2, {empty}, empty}.")


@figure("f3-cum-transitive-closure", size=(FULL * 0.85, 2.2), alt=ALT)
def transitive_closure(c):
    def width(code):
        return max(1.0, sum(width(m) for m in members(code)))

    def draw(code, x, y, root=False, px=None):
        col = "ink" if root else "accent"
        c.point((x, y), r=1.8, color=col)
        # the edge from a parent on the right comes in above right, so the label goes below right
        side = "above right" if root else "below right" if px is not None and px > x + 0.01 else "right"
        c.label((x, y), "x" if root else NAMES[code], pos=side, size="footnotesize", color=col)
        ms = members(code)
        left = x - sum(width(m) for m in ms) * 0.6
        for m in ms:
            w = width(m) * 1.2
            cx = left + w / 2
            c.segment((x, y), (cx, y - DY), color="muted", width=0.5)
            draw(m, cx, y - DY, px=x)
            left += w

    draw(X, 0, 0, root=True)
    c.label((3.4, -1.2), r"\operatorname{TC}(x) = \{\{\{\emptyset\}\}, 2, \{\emptyset\}, \emptyset\}", pos="right",
            size="footnotesize", color="accent")
