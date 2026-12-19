"""F7, Chapter 3, fig:cuho-kripke. Three Kripke models, each with the formulas that its root does not force.

The models are the countermodels that the command cuho -kripke of examples/F7/cuho prints: w0 {}; w1 {p} for
p ∨ ¬p, ¬¬p → p and Peirce's law; w0 {}; w1 {p}; w2 {} for ¬p ∨ ¬¬p; and w0 {}; w1 {p q}; w2 {p r} for
(p → q ∨ r) → (p → q) ∨ (p → r). The figure checks with forces(), the function Forces of the package, that the root
does not force the formulas under it.
"""

from f7cuho import forces, model, parse, show, tex

from mhb.figlib import FULL, figure

MODELS = [
    (model([[], ["p"]], [(0, 1)]), ["p ∨ ¬p", "¬¬p → p", "((p → q) → p) → p"], 0.75),
    (model([[], ["p"], []], [(0, 1), (0, 2)]), ["¬p ∨ ¬¬p"], 2.35),
    (model([[], ["p", "q"], ["p", "r"]], [(0, 1), (0, 2)]), ["(p → q ∨ r) → (p → q) ∨ (p → r)"], 4.2),
]
for k, fs, _ in MODELS:
    for f in fs:
        a = parse(f)
        assert show(a) == f and not forces(k, 0, a), f
# the middle root forces neither disjunct: ¬p fails because of w1, ¬¬p because of w2
K2 = MODELS[1][0]
assert forces(K2, 1, parse("p")) and forces(K2, 2, parse("¬p"))

H = 2.0
ALT = ("Three Kripke models drawn with the order going up, each world a dot with its name and its variables. Left: "
       "w0 with no variables, and w1 with p above it; under it, the formulas p or not p, not not p to p, and "
       "((p to q) to p) to p, which w0 does not force. Middle: w0 with no variables, w1 with p above it on the "
       "left, w2 with no variables above it on the right; under it, not p or not not p. Right: w0 with no "
       "variables, w1 with p and q above it on the left, w2 with p and r above it on the right; under it, "
       "(p to q or r) to (p to q) or (p to r).")


def _vals(v):
    return r"\{" + ", ".join(sorted(v)) + r"\}" if v else r"\emptyset"


@figure("f7-cuho-kripke", size=(FULL, H), alt=ALT)
def kripke(c):
    c.view(0, FULL, 0, H)
    y0, y1 = 0.95, 1.65
    for k, fs, xc in MODELS:
        n = len(k)
        place = {0: (xc, y0)}
        ups = [w for w in range(1, n)]
        for j, w in enumerate(ups):
            dx = 0.0 if len(ups) == 1 else (-0.45 if j == 0 else 0.45)
            place[w] = (xc + dx, y1)
        for w in ups:
            c.segment(place[0], place[w], color="muted", width=0.6)
        for w, (vals, _) in enumerate(k):
            side = "left" if place[w][0] < xc else "right"
            c.point(place[w], color="series1")
            c.label(place[w], rf"w_{w}", pos=side if w else "left", size="footnotesize", color="series1")
            c.label(place[w], _vals(vals), pos="above" if w else "right", size="footnotesize")
        for i, f in enumerate(fs):
            c.label((xc, 0.62 - 0.2 * i), tex(f), pos="center", size="footnotesize")
