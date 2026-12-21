"""D4, Chapter 5, fig:lll-witness-tree. A resampling log and the witness tree of its last step.

The events are A_1, ..., A_4 on the variables x_1, ..., x_5, where A_i depends on x_i and x_(i + 1), so A_i and A_j
share a variable when |i - j| <= 1. The log resamples A_1, A_3, A_2, A_4, A_1, A_2, A_1, A_3 at the steps 1, ..., 8.
The method: the program builds the witness tree tau(8) as in def:lll-witness-tree. The root has the label A_3 of
step 8. For s = 7, 6, ..., 1 in turn, if some vertex has a label that shares a variable with the event of step s (or
is that event), a child with the label of step s is attached to the deepest such vertex; else step s is skipped. The
program checks that the deepest vertex is unique each time, so that no rule for ties is needed, that only step 7 is
skipped, that the tree has depth 4, and that two vertices at the same depth have labels with no common variable.
"""

from mhb.figlib import FULL, figure, style

VARS = {i: {i, i + 1} for i in range(1, 5)}
LOG = [1, 3, 2, 4, 1, 2, 1, 3]


def near(i, j):
    return bool(VARS[i] & VARS[j])


def witness(log, t):
    nodes = [dict(label=log[t - 1], step=t, depth=0, parent=None)]
    skipped = []
    for s in range(t - 1, 0, -1):
        cand = [k for k, v in enumerate(nodes) if near(v["label"], log[s - 1])]
        if not cand:
            skipped.append(s)
            continue
        deep = max(nodes[k]["depth"] for k in cand)
        top = [k for k in cand if nodes[k]["depth"] == deep]
        assert len(top) == 1, (s, top)
        nodes.append(dict(label=log[s - 1], step=s, depth=deep + 1, parent=top[0]))
    return nodes, skipped


NODES, SKIPPED = witness(LOG, 8)
assert SKIPPED == [7] and max(v["depth"] for v in NODES) == 4
for a in NODES:
    for b in NODES:
        if a is not b and a["depth"] == b["depth"]:
            assert not near(a["label"], b["label"])
assert [(v["label"], v["step"], v["depth"]) for v in NODES] == [(3, 8, 0), (2, 6, 1), (1, 5, 2), (4, 4, 1),
                                                                (2, 3, 3), (3, 2, 4), (1, 1, 4)]


def layout(nodes):
    kids = {k: [j for j, v in enumerate(nodes) if v["parent"] == k] for k in range(len(nodes))}
    x, nxt = {}, [0]

    def place(k):
        if not kids[k]:
            x[k] = float(nxt[0])
            nxt[0] += 1
        else:
            for j in sorted(kids[k], key=lambda j: -nodes[j]["step"]):
                place(j)
            x[k] = sum(x[j] for j in kids[k]) / len(kids[k])

    place(0)
    return {k: (x[k], -nodes[k]["depth"]) for k in x}


POS = layout(NODES)

ALT = ("(a) A row of eight steps, 1 to 8, with the events A_1, A_3, A_2, A_4, A_1, A_2, A_1, A_3. Step 7 is gray: "
       "it is not in the tree. (b) A tree of depth 4. The root A_3 is step 8. Its children are A_2 of step 6 and A_4 "
       "of step 4. Below A_2 hangs a path A_1 of step 5, then A_2 of step 3, which has the two children A_3 of step "
       "2 and A_1 of step 1.")


@figure("d4-lll-witness-tree", size=(FULL, 2.3), panels=2, share=False, ratios=(1.6, 1), aspect="auto", alt=ALT)
def witness_tree(a, b):
    a.segment((0.6, 0), (8.4, 0), color="muted", width=style.CTRL)
    for s, i in enumerate(LOG, 1):
        skip = s in SKIPPED
        a.point((s, 0), color="muted" if skip else "ink", hollow=skip, r=2.2)
        a.label((s, 0), f"A_{{{i}}}", pos="above", size="footnotesize", color="muted" if skip else "ink")
        a.label((s, 0), str(s), pos="below", size="scriptsize", color="muted")
    a.caption = "the log, steps 1 to 8"
    for k, v in enumerate(NODES):
        if v["parent"] is not None:
            b.segment(POS[v["parent"]], POS[k], color="muted", width=style.VECTOR)
    for k, v in enumerate(NODES):
        b.point(POS[k], color="accent" if k == 0 else "ink", r=2.2)
        b.label(POS[k], f"A_{{{v['label']}}}", pos="right", size="footnotesize")
        b.label(POS[k], str(v["step"]), pos="left", size="scriptsize", color="muted")
    b.caption = r"the witness tree $\tau(8)$"
