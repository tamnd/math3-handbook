"""F9, Chapter 6, fig:cnch-nowhere-dense. A thin tree T in the binary tree, and a path that leaves it.

T is the tree of the sequences without two ones in a row. Each s in T has the extension s11 outside T, so [T]
is nowhere dense.
"""

from mhb.figlib import FULL, figure, tint

DEPTH = 5
C = "10110"
nodes = [""]
for s in nodes:
    if len(s) < DEPTH:
        nodes += [s + "0", s + "1"]
T = [s for s in nodes if "11" not in s]
assert len(nodes) == 63 and sum(len(s) == DEPTH for s in T) == 13
assert all(s[:-1] in T for s in T if s)                        # T is a tree
OUT = next(n for n in range(DEPTH + 1) if C[:n] not in T)
assert OUT == 4 and all(C[:n] in T for n in range(OUT))
W, DY = 0.3, 0.62


def place(s):
    span = 2 ** (DEPTH - len(s))
    first = int(s or "0", 2) * span
    return ((first + (span - 1) / 2) * W, -len(s) * DY)


ALT = ("A binary tree with the root at the top and five steps down. Thin grey lines show all branches. Thick dark "
       "lines show a part of them, the tree T, which has gaps from the second step on. A coloured path from the root "
       "goes along four nodes of T and at the fourth step goes to a node outside T. The part of the tree below this "
       "node is shaded, and no thick line is in it.")


@figure("f9-cnch-nowhere-dense", size=(FULL * 0.85, 2.3), alt=ALT)
def nowhere_dense(c):
    a, b = place(C[:OUT] + "0" * (DEPTH - OUT)), place(C[:OUT] + "1" * (DEPTH - OUT))
    top = place(C[:OUT])
    c.polygon([(top[0] - 0.12, top[1] + 0.12), (top[0] + 0.12, top[1] + 0.12), (b[0] + 0.12, b[1] - 0.12),
               (a[0] - 0.12, a[1] - 0.12)], color=None, fill=tint("accent", 0.75))
    for s in nodes[1:]:
        if s not in T:
            c.segment(place(s[:-1]), place(s), color="muted", width=0.35)
    for s in T[1:]:
        c.segment(place(s[:-1]), place(s), color="ink", width=1.5)
    c.polyline([place(C[:n]) for n in range(DEPTH + 1)], color="accent", width=2.0)
    for n in range(DEPTH + 1):
        c.point(place(C[:n]), r=2.4, color="accent")
    c.label(place(""), r"\emptyset", pos="above", size="footnotesize", gap=5)
    c.label(place(C), "c", pos="below", size="footnotesize", color="accent", gap=6)
    c.label(place("00000"), "T", pos="below", size="footnotesize", gap=6)
