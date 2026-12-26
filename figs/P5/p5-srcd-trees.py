"""P5, Chapter 5, fig:srcd-trees. The two codes of the opening as trees.

The trees come from the lists of the code words. The program checks that each code is prefix-free with the Kraft sum 1
and that both means are 2.2.
"""

from mhb.figlib import FULL, figure, tint

CHANCE = {"a": 0.4, "b": 0.2, "c": 0.2, "d": 0.1, "e": 0.1}
A = {"a": "00", "b": "01", "c": "10", "d": "110", "e": "111"}
B = {"a": "0", "b": "10", "c": "110", "d": "1110", "e": "1111"}
for code in (A, B):
    assert sum(2.0 ** -len(w) for w in code.values()) == 1
    assert not any(u != v and v.startswith(u) for u in code.values() for v in code.values())
    assert abs(sum(CHANCE[x] * len(w) for x, w in code.items()) - 2.2) < 1e-12


def tree(c, code):
    leaves = sorted(code.values())
    at = {w: (1.25 * i, -len(w)) for i, w in enumerate(leaves)}

    def place(u):
        if u not in at:
            (x0, _), (x1, _) = place(u + "0"), place(u + "1")
            at[u] = ((x0 + x1) / 2, -len(u))
        return at[u]

    place("")
    for u in at:
        if u:
            p, q = at[u[:-1]], at[u]
            c.segment(p, q, color="ink", width=0.8)
            mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            c.label(mid, u[-1], pos="above left" if u[-1] == "0" else "above right", size="footnotesize",
                    color="muted")
    for x, w in code.items():
        c.circle(at[w], 0.24, color="accent", width=0.8, fill=tint("accent", 0.85))
        c.label(at[w], x, pos="center", size="footnotesize")
        c.label((at[w][0], at[w][1] - 0.24), f"{CHANCE[x]:g}", pos="below", size="footnotesize")
    for u, p in at.items():
        if u not in leaves:
            c.point(p, r=1.4)


ALT = ("Two trees that grow downward. An edge to the left has the digit 0 and an edge to the right has 1. The leaves are "
       "circles with the letters a to e, and below each one is its chance 0.4, 0.2, 0.2, 0.1 or 0.1. Left tree: a, b and "
       "c are two edges below the root, d and e are three edges below it. Right tree: a is one edge below the root, b "
       "two, c three, and d and e four edges.")


@figure("p5-srcd-trees", size=(FULL, 2.3), panels=2, alt=ALT)
def trees(a, b):
    tree(a, A)
    tree(b, B)
    a.caption, b.caption = "code A", "code B"
