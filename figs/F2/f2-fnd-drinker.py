"""F2, Chapter 6, fig:fnd-drinker. The two cases of the derivation of the drinker formula
(exists x)(D(x) -> (forall y) D(y)). Left: from the assumption (forall y) D(y). Right: from the assumption
not (forall y) D(y), through (exists y) not D(y) and exists elimination. A line below names the step of or
elimination that joins the two trees.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2fnd", pathlib.Path(__file__).with_name("f2-fnd-opening.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)

ALLD = r"\forall y \, D(y)"
GOAL = r"\exists x \, (D(x) \to \forall y \, D(y))"

LEFT = F.n("exI", GOAL, F.n("impI", r"D(x) \to " + ALLD, F.h(ALLD, 1)))
RIGHT = F.n("exE", GOAL,
            F.n("neg1", r"\exists y \, \neg D(y)", F.h(r"\neg " + ALLD, 2)),
            F.n("exI", GOAL,
                F.n("impI", r"D(y) \to " + ALLD,
                    F.n("botE", ALLD, F.n("impE", r"\bot", F.h(r"\neg D(y)", 4), F.h("D(y)", 5))), label=5)),
            label=4, hl=True)

ALT = ("Two derivation trees. Left: from the assumption for all y D of y, labelled 1, implication introduction gives "
       "D of x implies for all y D of y, and existential introduction gives the drinker formula. Right: from the "
       "assumption not for all y D of y, labelled 2, the step marked (1) gives there is a y with not D of y. The second "
       "premise comes from the assumptions not D of y, labelled 4, and D of y, labelled 5: they give falsum, then for "
       "all y D of y, then D of y implies for all y D of y with label 5, then the drinker formula. Existential "
       "elimination with label 4, in colour, gives the drinker formula. A line below says that or elimination with "
       "labels 1 and 2, applied to excluded middle for for all y D of y, joins the two trees.")

H_IN = 2.0


@figure("f2-fnd-drinker", size=(FULL, H_IN), alt=ALT)
def drinker(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    ml, mr = F.measure(LEFT), F.measure(RIGHT)
    y0 = 1.1
    gap = (W - ml["w"] - mr["w"]) / 3
    F.draw(c, ml, gap, y0)
    F.draw(c, mr, 2 * gap + ml["w"], y0)
    c.label((W / 2, 0.3), r"{\vee}\mathrm{E}^{1,2} \text{ with } " + ALLD + r" \vee \neg " + ALLD
            + r"\text{ joins the two trees}", pos="center", size="small", color="muted")
