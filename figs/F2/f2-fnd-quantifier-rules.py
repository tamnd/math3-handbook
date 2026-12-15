"""F2, Chapter 6, fig:fnd-quantifier-rules. The rules for forall, exists and equality in one chart, introduction on the
left and elimination on the right, with the condition of each rule below it. The two eigenvariable conditions are in
the accent colour.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2fnd", pathlib.Path(__file__).with_name("f2-fnd-opening.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)


def leaf(tex, above=None):
    d = F.h(tex)
    if above:
        d["above"] = above
    return d


PHI = r"\varphi"
RULES = [
    (r"\forall",
     F.n("allI", r"\forall x \, \varphi", leaf(PHI)),
     (r"x \text{ not free in an open}", r"\text{assumption of the premise}"), True,
     F.n("allE", r"\varphi[t/x]", leaf(r"\forall x \, \varphi")),
     (r"t \text{ substitutable for } x \text{ in } \varphi",), False),
    (r"\exists",
     F.n("exI", r"\exists x \, \varphi", leaf(r"\varphi[t/x]")),
     (r"t \text{ substitutable for } x \text{ in } \varphi",), False,
     F.n("exE", r"\psi", leaf(r"\exists x \, \varphi"), leaf(r"\psi", [r"[\varphi]^{n}", r"\vdots"]), label="n"),
     (r"x \text{ not free in } \psi \text{ nor in another}", r"\text{open assumption of the second premise}"), True),
    (r"=",
     {"rule": "eqI", "f": None, "label": None, "sub": [leaf(r"\phantom{t}")], "tex": "t = t"},
     (r"\text{no premises}",), False,
     F.n("eqE", r"\varphi[u/x]", leaf("t = u"), leaf(r"\varphi[t/x]")),
     (r"t, u \text{ substitutable for } x \text{ in } \varphi",), False),
]

ALT = ("A chart with three rows, for the universal quantifier, the existential quantifier and equality, and two columns, "
       "introduction and elimination. Universal introduction infers for all x phi from phi; its condition, in colour, "
       "is that x is not free in an open assumption of the premise. Universal elimination infers phi with t for x from "
       "for all x phi, with t substitutable. Existential introduction infers there exists x phi from phi with t for x. "
       "Existential elimination infers psi from there exists x phi and a derivation of psi from the assumption phi "
       "with label n; its condition, in colour, is that x is not free in psi nor in another open assumption of the "
       "second premise. Equality introduction gives t equals t with no premises. Equality elimination infers phi with "
       "u for x from t equals u and phi with t for x.")

H_IN = 3.35


@figure("f2-fnd-quantifier-rules", size=(FULL, H_IN), alt=ALT)
def chart(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    xl, xi, xe = 0.35, 1.0 + (W - 1.0) / 4, 1.0 + 3 * (W - 1.0) / 4
    c.text((xi, H - 0.25), "Introduction", size="small")
    c.text((xe, H - 0.25), "Elimination", size="small")
    rows = [H - 1.75, H - 4.95, H - 7.2]
    for ys in (H - 3.06, H - 6.25):
        c.segment((0.1, ys), (W - 0.1, ys), color="light", width=0.4)
    for k, (sym, ri, ci, hi, re, ce, he) in enumerate(RULES):
        y = rows[k]
        c.label((xl, y + 0.3), sym, pos="center")
        for xc, r, cond, hl in ((xi, ri, ci, hi), (xe, re, ce, he)):
            m = F.measure(r)
            F.draw(c, m, xc - m["w"] / 2, y)
            for j, line in enumerate(cond):
                c.label((xc, y - 0.55 - 0.42 * j), line, pos="center", size="footnotesize",
                        color="accent" if hl else "muted")
