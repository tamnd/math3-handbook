"""S13, Chapter 9, fig:tre-bag. Two counters from a bag with two red counters, R1 and R2, and one blue counter B.
(a) With replacement: 3 times 3 paths. (b) Without replacement: 3 times 2 paths. The paths with two red counters
end in a dot."""

from mhb.figlib import FULL, figure
from _s13 import tree

C = [r"\mathrm{R}_1", r"\mathrm{R}_2", r"\mathrm{B}"]


@figure("s13-tre-bag", size=(FULL, 2.6), alt="Two trees for taking two counters from a bag with R1, R2 and B. (a) With replacement: three first branches, and from each of them the same three second branches, nine paths; four of them, R1R1, R1R2, R2R1 and R2R2, have two red counters. (b) Without replacement: three first branches, and from each only the two other counters, six paths; two of them, R1R2 and R2R1, have two red counters.")
def bag(c):
    out = tree(c, [C, C], at=(0.1, 0.0), dx=0.8, dy=0.24, size="scriptsize")
    red = [p for p, _ in out if "B" not in "".join(p)]
    assert len(out) == 9 and len(red) == 4
    for p, (x, y) in out:
        if p in red:
            c.point((x + 0.5, y), color="accent", r=1.8)
    c.text((0.9, -1.3), "(a) with replacement", pos="center", size="footnotesize")
    x0, dx, dy = 3.4, 0.8, 0.36
    leaves = [(a, b) for a in C for b in C if a != b]
    assert len(leaves) == 6
    top = (len(leaves) - 1) * dy / 2
    root = (x0, 0.0)
    c.point(root, color="ink", r=1.6)
    for i, a in enumerate(C):
        mid = (x0 + dx, top - (2 * i + 0.5) * dy)
        c.path([root, mid], color="accent", width=0.8)
        c.point(mid, color="ink", r=1.2)
        c.label(mid, a, pos="above", size="scriptsize", gap=2)
        for j, b in enumerate([b for b in C if b != a]):
            leaf = (x0 + 2 * dx, top - (2 * i + j) * dy)
            c.path([mid, leaf], color="accent", width=0.8)
            c.label(leaf, b, pos="right", size="scriptsize", gap=2)
            if "B" not in a + b:
                c.point((leaf[0] + 0.5, leaf[1]), color="accent", r=1.8)
    c.text((4.2, -1.3), "(b) without replacement", pos="center", size="footnotesize")
