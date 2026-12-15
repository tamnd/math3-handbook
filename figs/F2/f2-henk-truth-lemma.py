"""F2, Chapter 7, fig:henk-truth-lemma. The case of (exists x) phi in the truth lemma, from membership in T* to truth
in the term model A: the witness axiom, the hypothesis of the induction, the substitution lemma and the clause for
exists, in order.
"""

from mhb.figlib import FULL, figure

ALT = ("Five statements joined by arrows, in two rows. Upper row from left to right: there is x phi is in T star; an "
       "arrow labelled witness axiom leads to phi with c for x is in T star; an arrow labelled induction leads to A is "
       "a model of phi with c for x. An arrow down, labelled substitution lemma, leads to the lower row: phi holds in "
       "A under an assignment s with x changed to the class of c. An arrow to the left, in colour, labelled clause for exists, leads to "
       "A is a model of there is x phi.")

H_IN = 1.3


@figure("f2-henk-truth-lemma", size=(FULL, H_IN), alt=ALT)
def truth_lemma(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y1, y0 = H - 0.4, 0.45
    xa, xb, xc = 1.4, 6.3, 11.3
    c.label((xa, y1), r"\exists x \, \varphi \in T^{*}", pos="center", size="small")
    c.label((xb, y1), r"\varphi[c/x] \in T^{*}", pos="center", size="small")
    c.label((xc, y1), r"\mathfrak{A} \models \varphi[c/x]", pos="center", size="small")
    c.label((xc, y0), r"\mathfrak{A} \models \varphi \, [s(x \mid [c])]", pos="center", size="small")
    c.label((xa, y0), r"\mathfrak{A} \models \exists x \, \varphi", pos="center", size="small", color="accent")
    c.arrow((xa + 1.05, y1), (xb - 1.05, y1), color="muted", label=r"\text{witness axiom}", pos="above", at=0.5)
    c.arrow((xb + 1.05, y1), (xc - 1.05, y1), color="muted", label=r"\text{induction}", pos="above", at=0.5)
    c.arrow((xc, y1 - 0.3), (xc, y0 + 0.3), color="muted", label=r"\text{substitution lemma}", pos="left", at=0.5)
    c.arrow((xc - 1.35, y0), (xa + 1.05, y0), color="accent", label=r"\text{clause for } \exists", pos="below",
            at=0.5)
