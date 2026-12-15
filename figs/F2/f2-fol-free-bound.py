"""F2, Chapter 5, fig:fol-free-bound. The formula for all x R(x, y) implies there exists y R(x, y), with an arc from
each bound occurrence of a variable to the quantifier that binds it, and the free occurrences marked.

The program finds the free and bound occurrences by the definition: it walks the formula, keeps the set of the
variables bound at each point, and checks the result against the text of Example ex:fol-free-bound.
"""

from mhb.figlib import FULL, figure

# the formula as tokens; a quantifier is ("Q", symbol, variable), a variable is ("v", name)
TOKENS = [("Q", r"\forall", "x"), ("s", "R("), ("v", "x"), ("s", ","), ("v", "y"), ("s", ")"), ("s", r"\to"),
          ("Q", r"\exists", "y"), ("s", "R("), ("v", "x"), ("s", ","), ("v", "y"), ("s", ")")]
# the scope of each quantifier: (index of the quantifier, last index of its scope)
SCOPES = [(0, 5), (7, 12)]


def binder(i, var):
    """The index of the quantifier that binds the variable at position i, or None when the occurrence is free."""
    best = None
    for q, end in SCOPES:
        if q < i <= end and TOKENS[q][2] == var:
            best = q if best is None or q > best else best
    return best


OCC = [(i, t[1], binder(i, t[1])) for i, t in enumerate(TOKENS) if t[0] == "v"]
FREE = [(i, v) for i, v, b in OCC if b is None]
assert FREE == [(4, "y"), (9, "x")]
assert {v for _, v in FREE} == {"x", "y"}                     # FV is {x, y}
assert [(i, b) for i, _, b in OCC if b is not None] == [(2, 0), (11, 7)]

WIDTH = {"Q": 0.75, "v": 0.32, "s": 0.32}
WIDTH_S = {"R(": 0.45, ",": 0.2, ")": 0.25, r"\to": 0.8}

ALT = ("The formula for all x R(x, y) implies there exists y R(x, y), written in large type on one line. An arc above "
       "the line joins the x inside the first R(x, y) to the quantifier for all x, and another arc joins the y inside "
       "the second R(x, y) to the quantifier there exists y. The y in the first part and the x in the second part "
       "have no arc; they are drawn in the accent colour and marked free below the line.")

H_IN = 1.25


@figure("f2-fol-free-bound", size=(FULL, H_IN), alt=ALT)
def free_bound(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    widths = [WIDTH_S.get(t[1], WIDTH["s"]) if t[0] == "s" else WIDTH[t[0]] for t in TOKENS]
    total = sum(widths)
    x = (W - total) / 2
    y = 1.05
    xs = []
    for t, w in zip(TOKENS, widths):
        xs.append(x + w / 2)
        x += w
    free = {i for i, _ in FREE}
    for i, t in enumerate(TOKENS):
        if t[0] == "Q":
            c.label((xs[i], y), t[1] + " " + t[2], pos="center")
        elif t[0] == "v":
            col = "accent" if i in free else "ink"
            c.label((xs[i], y), t[1], pos="center", color=col)
            if i in free:
                c.text((xs[i], y - 0.55), "free", pos="center", size="scriptsize", color="accent")
        else:
            c.label((xs[i], y), t[1], pos="center")
    for i, _, b in OCC:
        if b is None:
            continue
        a, q = xs[b] + 0.15, xs[i]
        m, r = (a + q) / 2, (q - a) / 2
        c.arc((m, y + 0.3), r, 0, 180, color="muted", width=0.6, arrow="->")
