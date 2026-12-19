"""F7, Chapter 3, fig:cuho-canonical. The canonical model of ¬¬p → p.

The worlds are the prime theories that the command cuho -canonical of examples/F7/cuho prints for ¬¬p → p:
w0 = {}, w1 = {¬¬p → p}, w2 = {¬¬p}, w3 = {¬¬p → p, ¬p}, w4 = {¬¬p → p, ¬¬p, p}, with w1 and w2 above w0, w3 above
w1, and w4 above w1 and w2. The figure checks the truth lemma on this model with forces(): a world forces a
subformula exactly when the subformula is in the world. The worlds that do not force ¬¬p → p are marked.
"""

from f7cuho import forces, model, parse, show, subformulas, tex
from f7stlc import text_width

from mhb.figlib import figure

A = parse("¬¬p → p")
S = subformulas(A)
assert [show(b) for b in S] == ["¬¬p → p", "¬¬p", "¬p", "p", "⊥"]
WORLDS = [[], ["¬¬p → p"], ["¬¬p"], ["¬¬p → p", "¬p"], ["¬¬p → p", "¬¬p", "p"]]
COVER = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]
K = model([["p"] if "p" in w else [] for w in WORLDS], COVER)
for i, w in enumerate(WORLDS):
    for b in S:
        assert forces(K, i, b) == (show(b) in w), (i, show(b))
for i, w in enumerate(WORLDS):
    for j, v in enumerate(WORLDS):
        assert (j in K[i][1]) == set(w).issubset(v), (i, j)
FAIL = [i for i in range(len(WORLDS)) if not forces(K, i, A)]
assert FAIL == [0, 2]

W, H = 4.2, 2.0
BH = 0.13
PLACE = {0: (2.1, 0.3), 1: (1.1, 1.0), 2: (3.1, 1.0), 3: (0.6, 1.7), 4: (2.1, 1.7)}
ALT = ("Five boxes, the worlds of the canonical model of not not p to p, with the order going up. At the bottom, "
       "w0, the empty set. Above it, w1 containing not not p to p, on the left, and w2 containing not not p, on "
       "the right. Above w1, on the left, w3 containing not not p to p and not p. Above both w1 and w2, w4 "
       "containing not not p to p, not not p and p. The worlds w0 and w2, which do not force not not p to p, are "
       "marked.")


@figure("f7-cuho-canonical", size=(W, H), alt=ALT)
def canonical(c):
    c.view(0, W, 0, H)
    for lo, hi in COVER:
        (x0, y0), (x1, y1) = PLACE[lo], PLACE[hi]
        c.segment((x0, y0 + BH), (x1, y1 - BH), color="muted", width=0.6)
    for i, w in enumerate(WORLDS):
        x, y = PLACE[i]
        body = r"\{" + ", ".join(tex(f) for f in w) + r"\}" if w else r"\emptyset"
        col = "series2" if i in FAIL else "ink"
        t = rf"w_{i} = " + body
        half = text_width(t) / 2 + 0.08
        c.rounded_rect(x - half, y - BH, x + half, y + BH, 0.05, color=col, width=1.0 if i in FAIL else 0.5)
        c.label((x, y), t, pos="center", size="footnotesize", color=col)
