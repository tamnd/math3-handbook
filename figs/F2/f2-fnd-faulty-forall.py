"""F2, Chapter 6, fig:fnd-faulty-forall. A tree that breaks the eigenvariable condition and concludes the sentence
(forall x)(P(x) -> (forall x) P(x)), beside the structure with universe {0, 1} and P = {0} in which that sentence is
false.

The program checks the claim about the structure: P(0) holds, (forall x) P(x) fails, so the implication fails at x = 0
and the sentence is false.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2fnd", pathlib.Path(__file__).with_name("f2-fnd-opening.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)

U, P = [0, 1], {0}
all_p = all(a in P for a in U)
assert not all(not (a in P) or all_p for a in U)

TREE = F.n("allI", r"\forall x \, (P(x) \to \forall x \, P(x))",
           F.n("impI", r"P(x) \to \forall x \, P(x)",
               F.n("allI", r"\forall x \, P(x)", F.h("P(x)", 1), hl=True), label=1))

ALT = ("Left: a tree. The assumption P of x, labelled 1, gives for all x, P of x by universal introduction; this step is "
       "drawn in colour, since P of x is still open there. Implication introduction with label 1 gives P of x implies "
       "for all x P of x, and universal introduction gives the sentence for all x, P of x implies for all x P of x. "
       "Right: a structure with two elements, 0 drawn filled and 1 drawn hollow; the filled element is in P. At x "
       "equal to 0, P of 0 is true and for all x P of x is false.")

H_IN = 1.7


@figure("f2-fnd-faulty-forall", size=(FULL, H_IN), alt=ALT)
def faulty(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = F.measure(TREE)
    y0 = (H - F.height(m)) / 2
    F.draw(c, m, 0.1, y0)
    x0 = m["w"] + 1.6
    yp = H - 1.0
    for i, a in enumerate(U):
        c.point((x0 + 1.4 * i, yp), str(a), pos="below", hollow=a not in P, r=3.0)
    c.rounded_rect(x0 - 0.5, yp - 0.85, x0 + 1.9, yp + 0.45, 0.25, color="muted", width=0.5)
    c.label((x0 + 2.05, yp + 0.3), r"\mathfrak{A}", pos="right", size="small")
    c.label((x0 - 0.5, yp - 1.45), r"P^{\mathfrak{A}} = \{0\}", pos="right", size="small", gap=0)
    c.label((x0 - 0.5, yp - 2.25), r"x = 0\text{: } P(x) \text{ true, } \forall x \, P(x) \text{ false}", pos="right",
            size="small", gap=0)
    c.label((x0 - 0.5, yp - 3.0), r"\text{so the conclusion is false in } \mathfrak{A}",
            pos="right", size="small", gap=0, color="accent")
