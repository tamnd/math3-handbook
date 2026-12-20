"""F7, Chapter 8, fig:indt-recursor. The recipe for the type of a recursor, as a chart.

REC is the type of List.rec that TestRecursorTypes checks (examples/F7/indt). The program splits it at its arrows
into the five steps of the recipe of def:indt-recursor: the parameters, the motive, one case for each constructor
and the major premise. The case for cons is split again into the arguments of cons, the hypothesis for the
recursive argument tail, and the motive at the constructor. Each step is a box on the left, with the part of
List.rec that it makes on the right.
"""

from f7indt import split_arrows, tex

from mhb.figlib import FULL, figure

REC = ("{α : Type} → {motive : List α → Sort u} → motive List.nil → ((head : α) → (tail : List α) → motive tail → "
       "motive (List.cons head tail)) → (t : List α) → motive t")
P = split_arrows(REC)
assert len(P) == 6
PARAMS, MOTIVE, NIL, CONS, MAJOR = P[0], P[1], P[2], split_arrows(P[3][1:-1]), P[4] + " → " + P[5]
assert PARAMS == "{α : Type}" and MOTIVE.startswith("{motive") and NIL == "motive List.nil"
ARGS, HYP, GOAL = CONS[:2], CONS[2], CONS[3]
assert all(a.startswith("(") for a in ARGS) and HYP == "motive tail" and GOAL == "motive (List.cons head tail)"

STEPS = [
    ("the parameters, implicit", tex(PARAMS), "ink"),
    ("the motive", tex(MOTIVE), "ink"),
    ("a case for nil", tex(NIL), "series1"),
    ("a case for cons", None, "series2"),
    ("the major premise", tex(MAJOR), "ink"),
]
CONS_PARTS = [("arguments of cons", tex(" → ".join(ARGS))), ("hypothesis for tail", tex(HYP)),
              ("motive at cons", tex(GOAL))]

H = 2.45
ALT = ("A chart with five boxes on the left, joined top to bottom by arrows: the parameters, implicit; the motive; a "
       "case for nil; a case for cons; the major premise. On the right of each box, the part of the type of "
       "List.rec that it gives: the implicit alpha, the implicit motive from List alpha to Sort u, motive List.nil, "
       "the case for cons, and (t : List alpha) to motive t. The case for cons is shown in three parts: the "
       "arguments head and tail, the hypothesis motive tail, and the result motive of List.cons head tail.")


@figure("f7-indt-recursor", size=(FULL, H), alt=ALT)
def recursor(c):
    c.view(0, FULL, 0, H)
    bx0, bx1, xr, dy, h = 0.05, 1.55, 1.75, 0.46, 0.15
    ys = [H - 0.22 - i * dy for i in range(len(STEPS))]
    ys[4] -= 0.12
    for i, (y, (name, part, col)) in enumerate(zip(ys, STEPS)):
        c.rounded_rect(bx0, y - h, bx1, y + h, 0.05, color=col, width=0.6)
        c.text(((bx0 + bx1) / 2, y), name, pos="center", size="scriptsize", color=col)
        if i:
            c.arrow(((bx0 + bx1) / 2, ys[i - 1] - h), ((bx0 + bx1) / 2, y + h), width=0.5, color="muted")
        if part:
            c.arrow((bx1 + 0.02, y), (xr - 0.04, y), width=0.4, color="muted")
            c.label((xr, y), part, pos="right", gap=0, size="footnotesize", color=col)
    y = ys[3]
    x = xr
    c.arrow((bx1 + 0.02, y), (xr - 0.04, y), width=0.4, color="muted")
    cols = ["series2", "series3", "series4"]
    widths = [1.42, 0.9, 1.3]
    for i, ((name, part), col, w) in enumerate(zip(CONS_PARTS, cols, widths)):
        c.label((x + (0.06 if i else 0), y + 0.05), part, pos="right", gap=0, size="scriptsize", color="series2")
        if i < 2:
            c.label((x + w - 0.02, y + 0.05), r"\to", pos="center", size="scriptsize", color="series2")
        c.segment((x, y - 0.1), (x + w - 0.08, y - 0.1), color=col, width=0.6)
        c.text((x + (w - 0.08) / 2, y - 0.12), name, pos="below", size="scriptsize", color=col)
        x += w
