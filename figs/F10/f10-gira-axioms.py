"""F10, Chapter 4, fig:gira-axioms. The steps of the proof of Giraud's theorem and the conditions that they use.

Each step is a box with the conditions (G1) to (G5) that it uses itself, as in the table of Section 4.6. An arrow
goes from a step to each step that uses it. The program checks that the arrows form no cycle, by a topological
sort, that each of the five conditions is used by some step, and that the last step depends on each other step.
"""

from mhb.figlib import FULL, figure

STEPS = {
    "small": ("small site", {5}),
    "topology": ("topology", {2, 4, 5}),
    "images": ("images", {1, 3, 4}),
    "gluing": ("gluing rule", {1, 2, 4, 5}),
    "phi": ("$\\Phi$ fully faithful", {5}),
    "relation": ("relation", {2, 4, 5}),
    "left": ("left adjoint $L$", {3}),
    "unit": ("unit", {2, 4, 5}),
    "counit": ("counit", set()),
}
USES = [("small", "topology"), ("topology", "gluing"), ("topology", "phi"), ("gluing", "phi"),
        ("images", "relation"), ("relation", "left"), ("left", "unit"), ("phi", "unit"), ("unit", "counit"),
        ("phi", "counit")]

order, indeg = [], {s: 0 for s in STEPS}
for _, b in USES:
    indeg[b] += 1
ready = [s for s in STEPS if indeg[s] == 0]
while ready:
    s = ready.pop()
    order.append(s)
    for a, b in USES:
        if a == s:
            indeg[b] -= 1
            if indeg[b] == 0:
                ready.append(b)
assert len(order) == len(STEPS)                      # no cycle
assert set().union(*(c for _, c in STEPS.values())) == {1, 2, 3, 4, 5}


def above(s):
    out = {a for a, b in USES if b == s}
    for a in list(out):
        out |= above(a)
    return out


assert above("counit") == set(STEPS) - {"counit"}

AT = {"small": (0.0, 1.0), "topology": (1.25, 1.0), "gluing": (2.5, 1.0), "phi": (3.75, 1.0),
      "images": (0.0, 0.0), "relation": (1.25, 0.0), "left": (2.5, 0.0), "unit": (3.75, 0.0),
      "counit": (5.0, 0.5)}
W, H = 0.52, 0.27

ALT = ("Nine boxes in two rows, joined by arrows. The upper row is small site, topology, gluing rule and phi fully "
       "faithful. The lower row is images, relation, left adjoint L and unit. A ninth box, counit, sits at the "
       "right between the rows. Arrows run left to right along each row, from topology to phi, from phi down to "
       "unit, and from phi and from unit to counit. Each box lists the conditions G 1 to G 5 that its step uses.")


def conds(s):
    c = STEPS[s][1]
    return ", ".join(f"G{k}" for k in sorted(c)) if c else "no condition"


def edge_point(p, q):
    """The point where the segment from the center p toward q leaves the box at p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(W / abs(dx) if dx else 1e9, H / abs(dy) if dy else 1e9)
    return (p[0] + t * dx, p[1] + t * dy)


@figure("f10-gira-axioms", size=(FULL, 2.0), alt=ALT)
def axioms(c):
    for s, (name, _) in STEPS.items():
        x, y = AT[s]
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.08, color="accent" if s == "counit" else "ink", width=0.7)
        c.text((x, y + 0.09), name, size="scriptsize")
        c.text((x, y - 0.12), conds(s), size="scriptsize", color="muted")
    for a, b in USES:
        p, q = AT[a], AT[b]
        if (a, b) == ("topology", "phi"):        # over the box of the gluing rule
            top = p[1] + H + 0.16
            c.path([(p[0], p[1] + H), (p[0], top), (q[0], top), (q[0], q[1] + H)], color="muted", width=0.7,
                   arrow="->")
            continue
        c.arrow(edge_point(p, q), edge_point(q, p), color="muted", width=0.7)
