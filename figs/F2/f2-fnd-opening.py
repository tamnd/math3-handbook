"""F2, Chapter 6, fig:fnd-opening. A derivation of (forall x)(P(x) and Q(x)) -> (forall x) P(x) as a tree, beside the
same proof as a paragraph. The step of forall introduction is in the accent colour.

This file also holds the tools that the other figures of Chapter 6 load. They reuse the tree layout of Chapter 3
(f2-pnd-opening.py) with the conclusions given as LaTeX, and they add the names of the quantifier rules. The Go
package examples/F2/nd checks each derivation of the chapter in its tests; the figures draw those derivations.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

T.RULE_TEX.update({"allI": r"{\forall}\mathrm{I}", "allE": r"{\forall}\mathrm{E}", "exI": r"{\exists}\mathrm{I}",
                   "exE": r"{\exists}\mathrm{E}", "eqI": r"{=}\mathrm{I}", "eqE": r"{=}\mathrm{E}",
                   "neg1": r"(1)", "none": ""})

ROW = T.ROW


def n(rule, tex, *sub, label=None, hl=False):
    """A step of the rule with the conclusion tex; hl marks the step in the accent colour."""
    return {"rule": rule, "f": None, "label": label, "sub": list(sub), "tex": tex, "hl": hl}


def h(tex, label=None, hl=False):
    """An assumption; with a label it is drawn in brackets as a discharged assumption."""
    t = f"[{tex}]^{{{label}}}" if label is not None else tex
    return {"rule": "hyp", "f": None, "label": label, "sub": [], "tex": t, "hl": hl}


def draw(c, m, x0, y0, size=T.SIZE):
    """Draw the measured tree m with its left edge at x0 and its conclusion at height y0 (cm). A step with hl set has
    its conclusion, its bar and its rule name in the accent colour."""
    d = m["d"]
    col = "accent" if d.get("hl") else "ink"
    c.label((x0 + m["cx"], y0), m["tex"], pos="center", color=col, size=size)
    for i, a in enumerate(reversed(m.get("above", []))):
        c.label((x0 + m["cx"], y0 + 0.75 * ROW * (i + 1)), a, pos="center", color=col, size=size)
    if not m["kids"]:
        return
    yb = y0 + ROW / 2
    c.segment((x0 + m["bar"][0], yb), (x0 + m["bar"][1], yb), color=col, width=0.8 if d.get("hl") else 0.5)
    if m["lab"]:
        c.label((x0 + m["bar"][1] + 0.03, yb), m["lab"], pos="right", size="footnotesize", gap=0.5, color=col)
    for o, k in m["kids"]:
        draw(c, k, x0 + o, y0 + ROW, size)


measure, height = T.measure, T.tree_height

PQ = r"\forall x \, (P(x) \wedge Q(x))"
OPENING = n("impI", PQ + r" \to \forall x \, P(x)",
            n("allI", r"\forall x \, P(x)",
              n("andE1", "P(x)",
                n("allE", r"P(x) \wedge Q(x)", h(PQ, 1))), hl=True), label=1)

PROSE = [
    (r"\text{Assume } " + PQ + ".", "", False),
    (r"\text{Let } x \text{ be arbitrary.}", "", False),
    (r"\text{Then } P(x) \wedge Q(x) \text{ by the assumption.}", r"{\forall}\mathrm{E}", False),
    (r"\text{So } P(x).", r"{\wedge}\mathrm{E}", False),
    (r"\text{Since } x \text{ was arbitrary, } \forall x \, P(x).", r"{\forall}\mathrm{I}", True),
    (r"\text{Hence the implication holds.}", r"{\to}\mathrm{I}^{1}", False),
]

ALT = ("Left: a derivation tree. At the top is the discharged assumption for all x, P of x and Q of x, labelled 1. "
       "Universal elimination gives P of x and Q of x, conjunction elimination gives P of x, and universal "
       "introduction, drawn in colour, gives for all x, P of x. Implication introduction with label 1 gives the "
       "conclusion. Right: the same proof as six numbered lines, the last four with the names of their rules; the "
       "sentence 'since x was arbitrary' is marked as universal introduction, in colour.")

H_IN = 2.0


@figure("f2-fnd-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = measure(OPENING)
    y0 = (H - height(m)) / 2
    draw(c, m, 0.1, y0)
    x = m["w"] + 0.8
    for i, (s, r, hl) in enumerate(PROSE):
        y = H - 0.5 - i * 0.78
        col = "accent" if hl else "ink"
        c.label((x, y), f"{i + 1}.\\ " + s, pos="right", size="small", gap=0, color=col)
        if r:
            c.label((W - 0.05, y), r, pos="left", size="footnotesize", color=col, gap=0)
