"""A14, Chapter 10, fig:cln-hierarchy. Conditions on a variety V(A), with an arrow from each condition to one that
it implies: majority term -> near-unanimity term -> congruence distributive -> congruence modular -> Taylor term,
and Mal'cev term -> congruence permutable -> congruence modular. Checked: every node reaches the Taylor node, the
graph has no cycle, and on {0, 1} the majority and the Mal'cev operation x + y + z mod 2 satisfy their identities
and the Taylor identities used in the chapter."""

from itertools import product

from mhb.figlib import figure

EDGES = [("maj", "nu"), ("nu", "cd"), ("cd", "cm"), ("mal", "cp"), ("cp", "cm"), ("cm", "tay")]
NODES = ["maj", "nu", "cd", "mal", "cp", "cm", "tay"]


def reach(a):
    seen, todo = {a}, [a]
    while todo:
        u = todo.pop()
        for p, q in EDGES:
            if p == u and q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


assert all("tay" in reach(v) for v in NODES)
assert all(v not in reach(q) for v, q in EDGES)
maj = lambda a, b, c: (a & b) | (a & c) | (b & c)
mal = lambda a, b, c: a ^ b ^ c
for x, y in product((0, 1), repeat=2):
    assert maj(y, x, x) == maj(x, y, x) == maj(x, x, y) == x
    assert mal(x, x, y) == y and mal(x, y, y) == x
    assert mal(x, y, y) == mal(y, y, x) and mal(x, x, y) == mal(y, y, y)

ALT = ("Seven boxes with arrows. On the left, majority term points to near-unanimity term, which points to "
       "congruence distributive. On the right, Mal'cev term points to congruence permutable. Both congruence "
       "distributive and congruence permutable point to congruence modular, which points to Taylor term at the "
       "bottom.")

POS = {"maj": (0.0, 4.0), "nu": (0.0, 3.0), "cd": (0.0, 2.0), "mal": (5.0, 3.0), "cp": (5.0, 2.0),
       "cm": (2.5, 1.0), "tay": (2.5, 0.0)}
TEXT = {"maj": "majority term", "nu": "near-unanimity term", "cd": "congruence distributive",
        "mal": "Mal'cev term", "cp": "congruence permutable", "cm": "congruence modular", "tay": "Taylor term"}
W, H = 1.2, 0.22


@figure("a14-cln-hierarchy", size=(4.6, 2.6), alt=ALT)
def hierarchy(c):
    c.view(-1.35, 6.35, -0.35, 4.35)
    for k, (x, y) in POS.items():
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.08, color="series1" if k == "tay" else "ink", width=0.6)
        c.text((x, y), TEXT[k], size="scriptsize")
    for p, q in EDGES:
        (x0, y0), (x1, y1) = POS[p], POS[q]
        if x0 == x1:
            c.arrow((x0, y0 - H), (x1, y1 + H), width=0.6)
        else:
            s = 1.0 if x1 > x0 else -1.0
            c.arrow((x0 + 0.4 * s, y0 - H), (x1 - 0.4 * s, y1 + H), width=0.6)
