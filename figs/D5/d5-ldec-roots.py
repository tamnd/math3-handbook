"""D5, Chapter 13, fig:ldec-roots. The search tree of the algorithm of Roth and Ruckenstein for one polynomial Q.

Q = (y - 1 - 2x - 3x^2)(y - 1 - 2x)(y - 4 - x^2)(y - 5 - x^3)(y^2 - x) over the field with 7 elements, and k = 3. The
program runs the search on Q and checks the tree. TestTree in examples/D5/listdecode finds the same numbers of calls.
"""

from mhb.figlib import FULL, figure

P = 7


def mul(a, b):
    r = {}
    for (i, j), u in a.items():
        for (k, m), v in b.items():
            r[i + k, j + m] = (r.get((i + k, j + m), 0) + u * v) % P
    return {k: v for k, v in r.items() if v}


Q = {(0, 0): 1}
for f in ({(0, 1): 1, (0, 0): -1, (1, 0): -2, (2, 0): -3}, {(0, 1): 1, (0, 0): -1, (1, 0): -2},
          {(0, 1): 1, (0, 0): -4, (2, 0): -1}, {(0, 1): 1, (0, 0): -5, (3, 0): -1}, {(0, 2): 1, (1, 0): -1}):
    Q = mul(Q, f)

NODES, LIST = [()], []


def visit(q, c):
    if len(c) == 3:
        if all(j > 0 for _, j in q):
            LIST.append(c)
        return
    low = min(i for i, _ in q)
    q = {(i - low, j): v for (i, j), v in q.items()}
    for g in range(P):
        if sum(v * g**j for (i, j), v in q.items() if i == 0) % P == 0:
            new = {}
            for (i, j), v in q.items():
                t = {(i, 0): v}
                for _ in range(j):
                    t = mul(t, {(1, 1): 1, (0, 0): g} if g else {(1, 1): 1})
                for k, w in t.items():
                    new[k] = (new.get(k, 0) + w) % P
            NODES.append(c + (g,))
            visit({k: v for k, v in new.items() if v}, c + (g,))


visit(Q, ())
assert [sum(len(n) == s for n in NODES) for s in range(4)] == [1, 4, 3, 4]
assert sorted(LIST) == [(1, 2, 0), (1, 2, 3), (4, 0, 1)]

POS = {(): (3.6, 0), (1,): (1, -1), (4,): (3.4, -1), (5,): (5.2, -1), (0,): (7, -1), (1, 2): (1, -2), (4, 0): (3.4, -2),
       (5, 0): (5.2, -2), (1, 2, 0): (0.1, -3), (1, 2, 3): (1.9, -3), (4, 0, 1): (3.4, -3), (5, 0, 0): (5.2, -3)}
assert set(POS) == set(NODES)
ALT = ("A tree with the root on top. The root has the children 1, 4, 5 and 0. The child 0 has no children. The child "
       "1 has the child 2, with the leaves 0 and 3. The child 4 has the child 0 with the leaf 1. The child 5 has the "
       "child 0 with the leaf 0. Under the first three leaves are the polynomials 1 + 2x, 1 + 2x + 3x^2 and 4 + x^2, "
       "and under the last the words fails the test. Under the child 0 of the root stand the words no root.")
NAMES = {(1, 2, 0): "1 + 2x", (1, 2, 3): "1 + 2x + 3x^2", (4, 0, 1): "4 + x^2"}


@figure("d5-ldec-roots", size=(FULL * 0.85, 2.9), aspect="auto", alt=ALT)
def draw(c):
    for n, p in POS.items():
        if n:
            (x, y), g = POS[n[:-1]], 0.17  # the line ends before both labels
            c.segment((x + g * (p[0] - x), y - g), (p[0] - g * (p[0] - x), p[1] + g), color="ink", width=0.8)
    for n, p in POS.items():
        good = n in LIST
        c.label(p, str(n[-1]) if n else "Q", pos="center", size="footnotesize")
        if good:
            c.label((p[0], p[1] - 0.22), NAMES[n], pos="below", size="footnotesize", color="accent")
    c.text((5.2, -3.22), "fails the test", pos="below", size="footnotesize", color="muted")
    c.text((7, -1.22), "no root", pos="below", size="footnotesize", color="muted")
    for s, name in enumerate(["", "c_0", "c_1", "c_2"]):
        if name:
            c.label((-0.9, -s), name, pos="center", size="footnotesize", color="muted")
