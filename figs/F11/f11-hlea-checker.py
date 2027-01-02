"""F11, Chapter 12, fig:hlea-checker. The parts of the small checker.

Boxes: a text, a term, the pair Check and Infer with arrows in both directions, the values, Same and the answer. The
program checks that the boxes do not overlap and that each arrow joins two boxes.
"""

from mhb.figlib import figure

W, H = 5.2, 1.75
BOX = {                                       # x0, y0, x1, y1, words
    "text": (0.05, 1.05, 0.65, 1.35, "text"),
    "term": (1.05, 1.05, 1.65, 1.35, "term"),
    "check": (2.1, 1.35, 2.95, 1.65, r"\texttt{Check}"),
    "infer": (2.1, 0.75, 2.95, 1.05, r"\texttt{Infer}"),
    "value": (2.1, 0.1, 2.95, 0.4, "values"),
    "same": (3.5, 0.75, 4.2, 1.05, r"\texttt{Same}"),
    "answer": (4.35, 1.35, 5.15, 1.65, "yes / error"),
}
B = list(BOX.values())
for i, p in enumerate(B):
    for q in B[:i]:
        assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1]
ARROWS = [                                    # tail and tip; each end lies on the border of a box
    ((0.65, 1.2), (1.05, 1.2)), ((1.65, 1.25), (2.1, 1.45)), ((1.65, 1.15), (2.1, 0.95)),
    ((2.4, 1.35), (2.4, 1.05)), ((2.65, 1.05), (2.65, 1.35)), ((2.525, 0.75), (2.525, 0.4)),
    ((2.95, 1.42), (3.6, 1.05)), ((2.95, 0.25), (3.7, 0.75)), ((4.0, 1.05), (4.5, 1.35)),
]


def on_border(p):
    x, y = p
    return any(x0 <= x <= x1 and y0 <= y <= y1 and (x in (x0, x1) or y in (y0, y1)) for x0, y0, x1, y1, _ in B)


assert all(on_border(p) and on_border(q) for p, q in ARROWS)
ALT = ("Boxes joined by arrows. A text goes to a term. The term goes to Check and to Infer, which have arrows to each "
       "other. Infer has an arrow to values. Check and the values have arrows to Same, and Same has an arrow to the "
       "answer, yes or error.")


@figure("f11-hlea-checker", size=(W, H), alt=ALT)
def checker(c):
    c.view(0, W, 0, H)
    for k, (x0, y0, x1, y1, w) in BOX.items():
        kind = "accent" if k in ("check", "infer", "same") else "muted"
        c.rounded_rect(x0, y0, x1, y1, 0.06, color=kind, width=0.8)
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), w, size="scriptsize")
    for p, q in ARROWS:
        c.arrow(p, q, width=0.8)
