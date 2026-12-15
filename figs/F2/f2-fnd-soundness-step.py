"""F2, Chapter 6, fig:fnd-soundness-step. The case of universal introduction in the soundness proof. Left: the step
from phi, derived from the open assumptions Gamma, to (forall x) phi. Right: four statements about the structure A in a
square. From A |= Gamma [s] the coincidence theorem gives A |= Gamma [s(x|a)]; the induction hypothesis gives
A |= phi [s(x|a)] for each a; the clause for forall gives A |= (forall x) phi [s].
"""

from mhb.figlib import FULL, figure

ALT = ("Left: a rule step. The open assumptions Gamma stand above a vertical ellipsis and the formula phi; a bar with "
       "the label universal introduction leads to for all x phi. Below it: x is not free in Gamma. Right: four "
       "statements at the corners of a square. Top left: A satisfies Gamma under s. An arrow labelled coincidence "
       "leads to the top right: A satisfies Gamma under s with x changed to a. An arrow down, labelled induction "
       "hypothesis, leads to the bottom right: A satisfies phi under s with x changed to a, for each a. An arrow to "
       "the left, labelled clause for forall, in colour, leads to the bottom left: A satisfies for all x phi under s.")

H_IN = 1.75


@figure("f2-fnd-soundness-step", size=(FULL, H_IN), alt=ALT)
def soundness_step(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    xr, ym = 1.5, H / 2
    c.label((xr, ym + 1.35), r"\Gamma", pos="center", size="small")
    c.label((xr, ym + 0.8), r"\vdots", pos="center", size="small")
    c.label((xr, ym + 0.2), r"\varphi", pos="center", size="small")
    c.path([(xr - 0.7, ym - 0.12), (xr + 0.7, ym - 0.12)], color="ink", width=0.6)
    c.label((xr + 0.78, ym - 0.12), r"{\forall}\mathrm{I}", pos="right", size="footnotesize", gap=0)
    c.label((xr, ym - 0.45), r"\forall x \, \varphi", pos="center", size="small")
    c.label((xr, ym - 1.25), r"x \notin \operatorname{FV}(\Gamma)", pos="center", size="small", color="accent")
    x0, x1, y0, y1 = 5.6, 10.6, ym - 0.9, ym + 0.9
    c.label((x0, y1), r"\mathfrak{A} \models \Gamma [s]", pos="center", size="small")
    c.label((x1, y1), r"\mathfrak{A} \models \Gamma [s(x \mid a)]", pos="center", size="small")
    c.label((x1, y0), r"\mathfrak{A} \models \varphi [s(x \mid a)] \text{ for each } a", pos="center", size="small")
    c.label((x0, y0), r"\mathfrak{A} \models \forall x \, \varphi [s]", pos="center", size="small", color="accent")
    c.arrow((x0 + 1.05, y1), (x1 - 1.45, y1), color="muted", label=r"\text{coincidence}", pos="above", at=0.5)
    c.arrow((x1, y1 - 0.3), (x1, y0 + 0.3), color="muted", label=r"\text{induction}", pos="right", at=0.5)
    c.arrow((x1 - 1.95, y0), (x0 + 1.15, y0), color="accent", label=r"\text{clause for } \forall", pos="below",
            at=0.5)
