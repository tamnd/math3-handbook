"""F2, Chapter 2, fig:bool-nand-gates. Three circuits of NAND gates that compute not p, p and q, and p or q.

The program describes each circuit as a list of gates, evaluates it on all inputs, and checks that it computes the
function in its caption.
"""

import itertools
import math

from mhb.figlib import FULL, figure


def nand(a, b):
    return 1 - (a & b)


# a circuit is a list of gates (name, input, input); the last gate is the output
NOT = [("g", "p", "p")]
AND = [("g", "p", "q"), ("h", "g", "g")]
OR = [("g", "p", "p"), ("h", "q", "q"), ("k", "g", "h")]


def run(circuit, v):
    v = dict(v)
    for name, a, b in circuit:
        v[name] = nand(v[a], v[b])
    return v[circuit[-1][0]]


for p, q in itertools.product((0, 1), repeat=2):
    assert run(NOT, {"p": p}) == 1 - p
    assert run(AND, {"p": p, "q": q}) == (p & q)
    assert run(OR, {"p": p, "q": q}) == (p | q)

R = 0.22   # half the height of a gate


def gate(c, x, y):
    """A NAND gate with its body from x to x + 2R, inputs at (x, y +- R/2), output at (x + 2R + 0.1, y)."""
    arc = [(x + R + R * math.cos(t), y + R * math.sin(t)) for t in [math.pi / 2 - k * math.pi / 24 for k in range(25)]]
    c.path([(x, y - R), (x, y + R)] + arc + [(x, y - R)], color="ink", width=0.6)
    c.circle((x + 2 * R + 0.05, y), 0.05, color="ink", width=0.6, fill="white")
    return (x, y + R / 2), (x, y - R / 2), (x + 2 * R + 0.1, y)


def wire(c, pts):
    c.polyline(pts, color="ink", width=0.5)


ALT = ("Three circuits of NAND gates. Left: the input p goes to both inputs of one gate, whose output is not p. "
       "Middle: p and q go into one gate, and its output goes to both inputs of a second gate, whose output is p and "
       "q. Right: p goes to both inputs of one gate and q to both inputs of another; their outputs, not p and not q, "
       "go into a third gate, whose output is p or q.")


@figure("f2-bool-nand-gates", size=(FULL, 1.3), alt=ALT)
def gates(c):
    # left: not p
    a, b, o = gate(c, 0.6, 0.0)
    c.label((0.0, 0.0), "p", pos="left")
    wire(c, [(0.0, 0.0), (0.4, 0.0), (0.4, a[1]), a])
    wire(c, [(0.4, 0.0), (0.4, b[1]), b])
    c.point((0.4, 0.0), r=1.2)
    wire(c, [o, (o[0] + 0.3, 0.0)])
    c.label((o[0] + 0.3, 0.0), r"\neg p", pos="right", color="accent")
    # middle: p and q
    x0 = 2.6
    a, b, o = gate(c, x0 + 0.4, 0.0)
    c.label((x0, a[1]), "p", pos="left")
    c.label((x0, b[1]), "q", pos="left")
    wire(c, [(x0, a[1]), a])
    wire(c, [(x0, b[1]), b])
    a2, b2, o2 = gate(c, o[0] + 0.5, 0.0)
    j = o[0] + 0.25
    wire(c, [o, (j, 0.0)])
    wire(c, [(j, 0.0), (j, a2[1]), a2])
    wire(c, [(j, 0.0), (j, b2[1]), b2])
    c.point((j, 0.0), r=1.2)
    c.label(((o[0] + a2[0]) / 2, 0.0), r"p \uparrow q", pos="below", size="footnotesize", color="muted", gap=8)
    wire(c, [o2, (o2[0] + 0.3, 0.0)])
    c.label((o2[0] + 0.3, 0.0), r"p \wedge q", pos="right", color="accent")
    # right: p or q
    x0 = 6.4
    outs = []
    for name, y in (("p", 0.45), ("q", -0.45)):
        a, b, o = gate(c, x0 + 0.4, y)
        c.label((x0, y), name, pos="left")
        wire(c, [(x0, y), (x0 + 0.2, y), (x0 + 0.2, a[1]), a])
        wire(c, [(x0 + 0.2, y), (x0 + 0.2, b[1]), b])
        c.point((x0 + 0.2, y), r=1.2)
        outs.append(o)
    a3, b3, o3 = gate(c, outs[0][0] + 0.5, 0.0)
    wire(c, [outs[0], (outs[0][0] + 0.2, outs[0][1]), (outs[0][0] + 0.2, a3[1]), a3])
    wire(c, [outs[1], (outs[1][0] + 0.2, outs[1][1]), (outs[1][0] + 0.2, b3[1]), b3])
    c.label((outs[0][0] + 0.1, outs[0][1] + 0.05), r"\neg p", pos="above right", size="footnotesize", color="muted")
    c.label((outs[1][0] + 0.1, outs[1][1] - 0.05), r"\neg q", pos="below right", size="footnotesize", color="muted")
    wire(c, [o3, (o3[0] + 0.3, 0.0)])
    c.label((o3[0] + 0.3, 0.0), r"p \vee q", pos="right", color="accent")
