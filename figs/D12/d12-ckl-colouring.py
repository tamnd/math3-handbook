"""D12, Chapter 12, fig:ckl-colouring. The graph of the reduction to 3-colouring for C1 = (x1 or not x2 or x3).

The graph is built as ToColouring in examples/D12/sat/reduce.go builds it: the palette triangle T, F, B, a pair of
literal vertices for each variable joined to each other and to B, and two "or" triangles for the clause, whose output
is joined to F and B. The program searches all colourings with the palette fixed. It checks that the literal
colours x1 = T, x2 = T, x3 = F extend to a colouring with r of the colour of T, which it draws, and that no colouring gives all three literals
of the clause the colour of F.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint

LITS = ["x1", "nx1", "x2", "nx2", "x3", "nx3"]
V = ["T", "F", "B"] + LITS + ["p1", "q1", "r1", "p2", "q2", "r2"]
E = [("T", "F"), ("T", "B"), ("F", "B")]
for i in (1, 2, 3):
    E += [(f"x{i}", f"nx{i}"), (f"x{i}", "B"), (f"nx{i}", "B")]
E += [("p1", "q1"), ("p1", "r1"), ("q1", "r1"), ("x1", "p1"), ("nx2", "q1")]
E += [("p2", "q2"), ("p2", "r2"), ("q2", "r2"), ("r1", "p2"), ("x3", "q2")]
E += [("r2", "F"), ("r2", "B")]
assert len(V) == 3 + 2 * 3 + 6 * 1


def colourings(fixed):
    free = [v for v in V if v not in fixed]
    for cols in product(range(3), repeat=len(free)):
        col = dict(fixed, **dict(zip(free, cols)))
        if all(col[u] != col[v] for u, v in E):
            yield col


PALETTE = {"T": 0, "F": 1, "B": 2}
SHOWN = dict(PALETTE, x1=0, nx1=1, x2=0, nx2=1, x3=1, nx3=0)
COL = next(c for c in colourings(SHOWN) if c["r1"] == 0)
assert COL["r2"] == 0
assert not any(c["x1"] == 1 and c["nx2"] == 1 and c["x3"] == 1 for c in colourings(PALETTE))

POS = {"T": (1.6, 2.7), "F": (3.1, 2.7), "B": (2.35, 2.0),
       "x1": (0.9, 1.0), "nx1": (1.45, 1.0), "x2": (2.05, 1.0), "nx2": (2.6, 1.0), "x3": (3.2, 1.0),
       "nx3": (3.75, 1.0), "p1": (0.9, 0.3), "q1": (2.6, 0.3), "r1": (1.75, -0.25), "p2": (1.75, -0.95),
       "q2": (3.2, -0.95), "r2": (2.45, -1.5)}
NAME = {"T": "T", "F": "F", "B": "B", "x1": "x_1", "nx1": r"\neg x_1", "x2": "x_2", "nx2": r"\neg x_2", "x3": "x_3",
        "nx3": r"\neg x_3", "p1": "p", "q1": "q", "r1": "r", "p2": "p'", "q2": "q'", "r2": r"\text{out}"}
FILL = {0: tint("accent", 0.55), 1: "white", 2: tint("muted", 0.6)}

ALT = ("A graph. At the top, the palette triangle T, F, B, with T shaded in the accent colour, F white and B grey. "
       "Below it a row of six literal vertices x1, not x1, x2, not x2, x3, not x3; each pair is joined and every "
       "literal is joined to B. Below the row two triangles p, q, r and p', q', out: x1 is joined to p, not x2 to q, "
       "r to p' and x3 to q'. Dashed edges join out to F and B. The vertices are coloured for x1 = x2 = 1 and "
       "x3 = 0, and out has the colour of T.")


@figure("d12-ckl-colouring", size=(FULL * 0.95, 3.0), alt=ALT)
def colouring(c):
    for u, v in E:
        if u == "r2":
            via = [(4.35, -1.3), (4.35, 2.5), POS[v]] if v == "F" else [(4.15, -1.1), (4.15, 2.0), POS[v]]
            c.path([POS[u]] + via, color="muted", width=style.CTRL, dash="dashed", smooth=True)
        else:
            c.segment(POS[u], POS[v], color="ink" if "B" not in (u, v) else "muted", width=style.CTRL)
    for v, p in POS.items():
        c.circle(p, 0.19, color="ink", width=style.CTRL, fill=FILL[COL[v]])
        c.label(p, NAME[v], pos="center", size="scriptsize")
