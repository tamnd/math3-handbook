"""F7, Chapter 10, fig:univ-hurkens. The steps of Hurkens's paradox as a chain of boxes.

Top row: the universe U with the maps τ and σ, the equation eq:univ-sigma-tau, and the point Ω with the class Δ.
Bottom row: the lemmas ℓ1 and ℓ2 of thm:univ-hurkens and the closed term ℓ2 ℓ1 : ⊥. The solid arrows give the
order of the definitions, and the dashed arrows mark the two uses of the equation. The program checks that each
box is the end of some arrow except the first, so the chain is connected.
"""

from mhb.figlib import FULL, figure

H = 1.85
TOP, BOT, BH = 1.25, 0.12, 0.5
BOXES = {
    "U": ((0.05, 1.0), TOP, r"U,\ \tau,\ \sigma", "universe and maps"),
    "eq": ((1.25, 3.85), TOP, r"\sigma\,(\tau\,t)\,p = t\,(\lambda y.\,p\,(\tau\,(\sigma\,y)))", "the equation"),
    "OD": ((4.1, 5.25), TOP, r"\Omega,\ \Delta", "point and class"),
    "l1": ((0.05, 2.0), BOT, r"\ell_1", r"$\Omega$ lies in every inductive class"),
    "l2": ((2.3, 3.85), BOT, r"\ell_2", "this is false"),
    "end": ((4.1, 5.25), BOT, r"\ell_2\,\ell_1 : \bot", "a closed term"),
}
SOLID = [("U", "eq"), ("eq", "OD"), ("l1", "l2"), ("l2", "end")]
DASHED = [("eq", "l1"), ("eq", "l2")]
assert {b for _, b in SOLID + DASHED} == set(BOXES) - {"U"}

ALT = ("Six boxes in two rows. Top row, joined by arrows from left to right: U, tau, sigma, the universe and maps; the "
       "equation sigma (tau t) p = t (lambda y. p (tau (sigma y))); Omega, Delta, the point and class. Bottom row, "
       "joined by arrows: l1, Omega lies in every inductive class; l2, this is false; l2 l1 : bottom, a closed term. "
       "Dashed arrows go down from the equation to l1 and to l2.")


def mid(name, side):
    (x0, x1), y, _, _ = BOXES[name]
    return {"r": (x1, y + BH / 2), "l": (x0, y + BH / 2), "b": ((x0 + x1) / 2, y), "t": ((x0 + x1) / 2, y + BH)}[side]


@figure("f7-univ-hurkens", size=(FULL, H), alt=ALT)
def hurkens(c):
    c.view(0, FULL, 0, H)
    for name, ((x0, x1), y, tex, words) in BOXES.items():
        col = "series2" if name == "end" else "muted"
        c.rounded_rect(x0, y, x1, y + BH, 0.08, color=col, width=0.5)
        c.label(((x0 + x1) / 2, y + 0.33), tex, pos="center", size="footnotesize",
                color="series2" if name == "end" else "ink")
        c.text(((x0 + x1) / 2, y + 0.12), words, pos="center", size="scriptsize", color="muted")
    for a, b in SOLID:
        c.arrow(mid(a, "r"), mid(b, "l"), color="ink", width=0.5)
    for b in ("l1", "l2"):
        p, q = mid("eq", "b"), mid(b, "t")
        c.arrow((p[0] + (-0.4 if b == "l1" else 0.4), p[1]), q, color="series1", width=0.5, dash="dashed")
