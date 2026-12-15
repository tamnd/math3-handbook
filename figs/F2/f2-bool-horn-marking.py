"""F2, Chapter 2, fig:bool-horn-marking. The marking algorithm on the Horn clauses p, p -> q, p and q -> r, r and s -> t
and the goal not t.

The program runs the marking algorithm, checks that it marks p in step 1 and q and r in step 2 in this order, that
the rule for t does not fire, that the goal is satisfied, and that the answer p = q = r = 1, s = t = 0 satisfies the
five clauses.
"""

from mhb.figlib import FULL, figure

FACTS = ["p"]
RULES = [(["p"], "q"), (["p", "q"], "r"), (["r", "s"], "t")]
GOALS = [["t"]]

marked = []
steps = {}
for x in FACTS:
    marked.append(x)
    steps[x] = 1
changed = True
while changed:
    changed = False
    for body, head in RULES:
        if all(b in marked for b in body) and head not in marked:
            marked.append(head)
            steps[head] = 2
            changed = True
assert marked == ["p", "q", "r"] and steps == {"p": 1, "q": 2, "r": 2}
assert not any(all(g in marked for g in goal) for goal in GOALS)
V = {x: int(x in marked) for x in "pqrst"}
assert V == {"p": 1, "q": 1, "r": 1, "s": 0, "t": 0}
assert all(V[x] for x in FACTS)
assert all((not all(V[b] for b in body)) or V[h] for body, h in RULES)
assert all(not all(V[g] for g in goal) for goal in GOALS)

ALT = ("Five variables drawn as circles: p, q, r, s and t. Arrows show the rules: p to q; p and q together to r; r and "
       "s together to t. The fact p is marked in step 1, and q and r are marked in step 2, so these three circles are "
       "filled. The circles s and t are not filled, and the arrows of the rule for t are dashed, since the rule never "
       "fires. Beside t, the goal not t is satisfied. Below, the answer: p, q, r equal 1 and s, t equal 0.")


@figure("f2-bool-horn-marking", size=(FULL, 1.7), alt=ALT)
def horn(c):
    pos = {"p": (0.0, 0.0), "q": (1.6, 0.9), "r": (3.2, 0.0), "s": (3.2, 1.6), "t": (5.4, 0.8)}
    R = 0.22

    def edge(a, b, dash="solid", color="ink"):
        (x0, y0), (x1, y1) = a, b
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        u = ((x1 - x0) / d, (y1 - y0) / d)
        return (x0 + u[0] * R, y0 + u[1] * R), (x1 - u[0] * R, y1 - u[1] * R)

    # rule p -> q
    a, b = edge(pos["p"], pos["q"])
    c.arrow(a, b, color="ink")
    # rule p and q -> r through a junction
    j = (2.3, 0.15)
    for v in ("p", "q"):
        a, _ = edge(pos[v], j)
        c.segment(a, j, color="ink", width=0.5)
    _, b = edge(j, pos["r"])
    c.arrow(j, b, color="ink")
    c.point(j, r=1.3)
    # rule r and s -> t through a junction, never fired
    j2 = (4.3, 0.8)
    for v in ("r", "s"):
        a, _ = edge(pos[v], j2)
        c.segment(a, j2, color="muted", width=0.5, dash="dashed")
    _, b = edge(j2, pos["t"])
    c.arrow(j2, b, color="muted")
    c.point(j2, r=1.3, color="muted")
    for x, (px, py) in pos.items():
        on = x in marked
        c.circle((px, py), R, color="accent" if on else "ink", width=0.6, fill="accent" if on else "white")
        c.label((px, py), x, pos="center", color="white" if on else "ink")
        if on:
            c.label((px, py - R), rf"\text{{step {steps[x]}}}", pos="below", color="accent", size="footnotesize")
    c.label((-0.3, 0.0), r"\text{fact}", pos="left", size="footnotesize", color="muted")
    c.label((5.4 + R, 0.8), r"\text{goal } \neg t\text{: satisfied}", pos="right", size="footnotesize")
    c.label((2.9, -0.95), r"p = q = r = 1, \quad s = t = 0", pos="center", color="accent")
