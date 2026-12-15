"""F2, Chapter 5, fig:fol-satisfaction-recursion. The satisfaction of for all x there exists y (x < y) in the order on
{0, 1, 2, 3}, as the tree of the recursion of Definition def:fol-satisfaction.

The program computes each node of the tree from the clauses: a leaf is x < y under s(x | a)(y | b), a node for
there exists y is true when one of its leaves is true, and the root is true when each of its children is true.
"""

from mhb.figlib import FULL, figure

U = range(4)
LEAF = {(a, b): a < b for a in U for b in U}
MID = {a: any(LEAF[a, b] for b in U) for a in U}
ROOT = all(MID[a] for a in U)
assert MID == {0: True, 1: True, 2: True, 3: False} and ROOT is False

ALT = ("A tree with three levels. The root is for all x there exists y (x less than y), marked false. It has four "
       "children, one for each value a = 0, 1, 2, 3 of x; each child is there exists y (x less than y), marked true "
       "for a = 0, 1, 2 and false for a = 3. Each child has four leaves, one for each value b = 0, 1, 2, 3 of y, "
       "marked T when a is less than b and F otherwise. Under a = 3 all four leaves are F.")

H_IN = 2.1


@figure("f2-fol-satisfaction-recursion", size=(FULL, H_IN), alt=ALT)
def recursion(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    leaf_dx, group_gap = 0.72, 0.55
    width = 16 * leaf_dx + 3 * group_gap
    x0 = (W - width) / 2 + leaf_dx / 2
    y_root, y_mid, y_leaf = H - 0.45, H - 2.0, 0.95
    leaf_x = {}
    for a in U:
        for b in U:
            leaf_x[a, b] = x0 + (4 * a + b) * leaf_dx + a * group_gap
    mid_x = {a: (leaf_x[a, 0] + leaf_x[a, 3]) / 2 for a in U}
    root_x = W / 2

    def mark(ok):
        return ("T", "ink") if ok else ("F", "accent")

    c.label((root_x, y_root), r"\forall x \, \exists y \, (x < y)", pos="center", size="small")
    t, col = mark(ROOT)
    c.text((root_x + 1.75, y_root), t, pos="center", size="small", color=col)
    for a in U:
        c.segment((root_x, y_root - 0.3), (mid_x[a], y_mid + 0.55), color="muted", width=0.5)
        c.label((mid_x[a], y_mid + 0.32), f"a = {a}", pos="center", size="scriptsize", color="muted")
        c.label((mid_x[a], y_mid - 0.05), r"\exists y \, (x < y)", pos="center", size="footnotesize")
        t, col = mark(MID[a])
        c.text((mid_x[a] + 1.15, y_mid - 0.05), t, pos="center", size="footnotesize", color=col)
        for b in U:
            c.segment((mid_x[a], y_mid - 0.3), (leaf_x[a, b], y_leaf + 0.55), color="light", width=0.5)
            c.label((leaf_x[a, b], y_leaf + 0.3), f"b = {b}", pos="center", size="scriptsize", color="muted")
            t, col = mark(LEAF[a, b])
            c.text((leaf_x[a, b], y_leaf - 0.15), t, pos="center", size="footnotesize",
                   color=col if not MID[a] else ("ink" if LEAF[a, b] else "muted"))
