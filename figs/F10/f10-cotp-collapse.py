"""F10, Chapter 9, fig:cotp-collapse. A chain of countable conditions and its union, in the collapse forcing.

A condition of the collapse forcing is a countable partial function from omega_1 to P(N). The picture shows a finite
window of omega_1, the places 0, ..., 11, and the first four steps q_0 >= q_1 >= q_2 >= q_3 of the chain of Lemma
cotp-closed, where q_{n+1} decides the sentence "n is in X" for a name X. The last row is the union q of the chain.
Each step adds a few places; a place carries a letter for the subset of N it gets. The program checks that each row
extends the row above it, that the union extends every row, that the union is a function (no place gets two values),
and that it adds no place that no row has.
"""

from mhb.figlib import FULL, figure

PLACES = list(range(12))
STEPS = [
    {0: "a"},
    {0: "a", 3: "b"},
    {0: "a", 3: "b", 4: "c", 9: "d"},
    {0: "a", 1: "e", 3: "b", 4: "c", 9: "d"},
]
UNION = {}
for q in STEPS:
    for k, v in q.items():
        assert UNION.get(k, v) == v
        UNION[k] = v


def extends(q, p):
    return all(k in q and q[k] == v for k, v in p.items())


for i in range(len(STEPS) - 1):
    assert extends(STEPS[i + 1], STEPS[i]) and STEPS[i + 1] != STEPS[i]
assert all(extends(UNION, q) for q in STEPS)
assert set(UNION) == set().union(*STEPS)

W = 0.5
ROWNAMES = ["q_0", "q_1", "q_2", "q_3"]
DECIDES = ["", "\\text{decides } 0 \\in X", "\\text{decides } 1 \\in X", "\\text{decides } 2 \\in X"]

ALT = ("Five rows of twelve cells for the places 0 to 11 of omega 1. Rows q0 to q3: q0 has place 0 with the letter a; "
       "q1 adds place 3 with b; q2 adds places 4 and 9 with c and d; q3 adds place 1 with e. To the right, q1, q2 and "
       "q3 decide whether 0, 1 and 2 lie in X. A dotted gap follows, and the last row, the union q, has the places 0, 1, 3, 4 and 9 "
       "with the letters a, e, b, c and d.")


@figure("f10-cotp-collapse", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def collapse(c):
    c.view(-0.8, 12 * W + 2.6, -0.45, 5.6 * W + 0.35)
    rows = [(ROWNAMES[i], STEPS[i], (5.2 - i) * W) for i in range(4)] + [("q", UNION, 0.0)]
    for name, q, y in rows:
        c.label((-0.1, y + W / 2), name, pos="left", size="scriptsize")
        for k in PLACES:
            x0, x1 = k * W, (k + 1) * W
            box = [(x0, y), (x1, y), (x1, y + W * 0.8), (x0, y + W * 0.8)]
            if k in q:
                c.polygon(box, fill="accent", color="ink", width=0.5)
                c.label(((x0 + x1) / 2, y + W * 0.4), q[k], pos="center", size="tiny", color="white")
            else:
                c.polygon(box, fill="light", color="muted", width=0.4)
    for i, d in enumerate(DECIDES):
        if d:
            c.label((12 * W + 0.15, (5.2 - i) * W + W * 0.4), d, pos="right", size="tiny", color="muted")
    for k in (1, 2, 3):
        c.point((6 * W, 1.2 * W + k * 0.14), color="muted", r=0.9)
    c.text((12 * W + 0.15, W * 0.4), "the union", pos="right", size="tiny", color="accent")
    for k in (0, 4, 8):
        c.label(((k + 0.5) * W, 5.2 * W + 0.8 * W), str(k), pos="above", size="tiny", color="muted")
