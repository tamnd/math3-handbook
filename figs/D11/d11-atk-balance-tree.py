"""D11, Chapter 1, fig:atk-balance-tree. The tree of all placements of the weights 1 and 2 on a balance.

Each node below the root is one step: a weight and the pan it goes on. A step that makes the right pan heavier ends
its branch with a cross. The method: the program builds the tree by trying each weight on each pan, as the brute
force of examples/D11/smallcases does, and checks that 3 leaves survive: 2 left then 1 left, 2 left then 1 right,
and 1 left then 2 left.
"""

from mhb.figlib import FULL, figure, tint


def tree(rest, left, right):
    """A list of (weight, pan, allowed, children)."""
    out = []
    for w in sorted(rest, reverse=True):
        for pan in ("L", "R"):
            l2, r2 = (left + w, right) if pan == "L" else (left, right + w)
            ok = r2 <= l2
            out.append((w, pan, ok, tree(rest - {w}, l2, r2) if ok else []))
    return out


T = tree(frozenset({1, 2}), 0, 0)


def leaves(t, path=()):
    for w, pan, ok, ch in t:
        if ok and not ch:
            yield path + ((w, pan),)
        yield from leaves(ch, path + ((w, pan),)) if ok else ()


GOOD = sorted(leaves(T))
assert GOOD == sorted([((2, "L"), (1, "L")), ((2, "L"), (1, "R")), ((1, "L"), (2, "L"))])

ALT = ("A tree drawn downward. The root is the empty balance. Its four children are 2 left, 2 right, 1 left and 1 "
       "right; 2 right and 1 right end with a cross. Under 2 left are 1 left and 1 right, both allowed. Under 1 left "
       "are 2 left, allowed, and 2 right, which ends with a cross. The three allowed leaves are in the accent.")

NAME = {"L": "left", "R": "right"}


@figure("d11-atk-balance-tree", size=(FULL, 1.9), alt=ALT)
def balance_tree(c):
    root = (3.5, 2.0)
    c.rounded_rect(root[0] - 0.45, root[1] - 0.18, root[0] + 0.45, root[1] + 0.18, 0.08, color="ink", width=0.6)
    c.text(root, "start")
    xs = [0.5, 2.5, 4.5, 6.5]
    for (w, pan, ok, ch), x in zip(T, xs):
        p = (x, 1.0)
        c.segment((root[0], root[1] - 0.2), (x, 1.2), color="ink" if ok else "muted", width=0.6)
        words = f"{w} {NAME[pan]}"
        c.text(p, words, color="ink" if ok else "muted")
        if not ok:
            c.label((x, 0.62), r"\times", pos="center", color="muted", size="large")
            continue
        for k, (w2, pan2, ok2, _) in enumerate(ch):
            q = (x - 0.55 + 1.1 * k, 0.0)
            c.segment((x, 0.82), (q[0], 0.18), color="accent" if ok2 else "muted", width=0.6)
            if ok2:
                c.rounded_rect(q[0] - 0.42, -0.17, q[0] + 0.42, 0.17, 0.08, color="accent", width=0.6,
                               fill=tint("accent", 0.88))
            c.text(q, f"{w2} {NAME[pan2]}", color="ink" if ok2 else "muted")
            if not ok2:
                c.label((q[0], -0.38), r"\times", pos="center", color="muted", size="large")
