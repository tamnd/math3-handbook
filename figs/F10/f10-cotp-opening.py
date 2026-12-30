"""F10, Chapter 9, fig:cotp-opening. A tree of conditions and the truth of "7 is in the generic set".

A condition is a finite partial function from the natural numbers to {0, 1}, stored as a dict. The tree shows the
empty condition at the top and, under each node, some conditions that extend it. The program computes the status of
the sentence "7 is in the generic set" at each node: forced when the condition sends 7 to 1, its negation forced
when the condition sends 7 to 0, and undecided otherwise (Section 9.4). It checks that each edge goes from a
condition to an extension, that an extension keeps a decided status, and that each undecided node has a decided
node below it, as the density of the deciding conditions says.
"""

from mhb.figlib import FULL, figure

NODES = {
    "e": {},
    "a": {7: 1},
    "b": {3: 1},
    "c": {7: 0},
    "a1": {7: 1, 8: 0},
    "b1": {3: 1, 7: 1},
    "b2": {3: 1, 7: 0},
    "c1": {2: 1, 7: 0},
}
EDGES = [("e", "a"), ("e", "b"), ("e", "c"), ("a", "a1"), ("b", "b1"), ("b", "b2"), ("c", "c1")]
POS = {"e": (5.0, 3.0), "a": (1.8, 1.7), "b": (5.0, 1.7), "c": (8.2, 1.7),
       "a1": (1.8, 0.4), "b1": (4.0, 0.4), "b2": (6.0, 0.4), "c1": (8.2, 0.4)}


SIDE = {"e": "above", "a": "left", "b": "right", "c": "right"}


def extends(q, p):
    return all(k in q and q[k] == v for k, v in p.items())


def status(p):
    """1 if p forces 7 in the set, 0 if p forces its negation, None if p decides nothing."""
    return p.get(7)


for p, q in EDGES:
    assert extends(NODES[q], NODES[p]) and NODES[q] != NODES[p]
    if status(NODES[p]) is not None:
        assert status(NODES[q]) == status(NODES[p])
for n, p in NODES.items():
    if status(p) is None:
        below = [q for (a, q) in EDGES if a == n]
        assert any(status(NODES[q]) is not None for q in below)
assert [status(NODES[n]) for n in ("e", "a", "b", "c")] == [None, 1, None, 0]


def tex(p):
    if not p:
        return "\\varnothing"
    return "\\{" + ",\\, ".join(f"{k}{{\\mapsto}}{v}" for k, v in sorted(p.items())) + "\\}"


ALT = ("A tree of conditions with the empty condition at the top. Below it are the conditions 7 maps to 1, 3 maps "
       "to 1, and 7 maps to 0. Below these are the conditions 7 to 1 and 8 to 0; 3 to 1 and 7 to 1; 3 to 1 and 7 to "
       "0; 2 to 1 and 7 to 0. Nodes that send 7 to 1 are filled and marked as forcing that 7 is in the set, nodes "
       "that send 7 to 0 are hollow and marked as forcing that 7 is not in the set, and the empty condition and 3 "
       "to 1 are grey and decide nothing.")


@figure("f10-cotp-opening", size=(FULL * 0.9, 2.1), aspect="auto", alt=ALT)
def opening(c):
    c.view(0.0, 10.0, -0.25, 3.45)
    for p, q in EDGES:
        c.segment(POS[p], POS[q], color="muted")
    for n, p in NODES.items():
        s = status(p)
        if s == 1:
            c.point(POS[n], color="accent", r=2.4)
        elif s == 0:
            c.point(POS[n], color="accent", hollow=True, r=2.4)
        else:
            c.point(POS[n], color="muted", r=2.4)
        c.label(POS[n], tex(p), pos=SIDE.get(n, "below"), size="scriptsize", gap=4.0,
                color="ink" if s is not None else "muted")
    c.text((0.0, 3.2), "filled: forces 7 in the set", pos="right", size="scriptsize", color="accent")
    c.text((0.0, 2.85), "hollow: forces 7 not in the set", pos="right", size="scriptsize", color="accent")
    c.text((0.0, 2.5), "grey: decides nothing", pos="right", size="scriptsize", color="muted")
