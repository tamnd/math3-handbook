"""F2, Chapter 6, fig:fnd-exists-elim. Exists elimination as "let x be such that": the derivation of
(exists x)(P(x) and Q(x)) |- (exists x) P(x) and (exists x) Q(x), with a dashed box around the derivation of the second
premise, beside the same proof in lines with the same box.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2fnd", pathlib.Path(__file__).with_name("f2-fnd-opening.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)

PQ = r"P(x) \wedge Q(x)"
GOAL = r"\exists x \, P(x) \wedge \exists x \, Q(x)"
TREE = F.n("exE", GOAL, F.h(r"\exists x \, (" + PQ + ")"),
           F.n("andI", GOAL,
               F.n("exI", r"\exists x \, P(x)", F.n("andE1", "P(x)", F.h(PQ, 1))),
               F.n("exI", r"\exists x \, Q(x)", F.n("andE2", "Q(x)", F.h(PQ, 1)))), label=1)

LINES = [
    (r"\text{We have } \exists x \, (" + PQ + ").", False),
    (r"\text{Let } x \text{ be such that } " + PQ + ".", True),
    (r"\text{Then } P(x)\text{, so } \exists x \, P(x).", True),
    (r"\text{Also } Q(x)\text{, so } \exists x \, Q(x).", True),
    (r"\text{So } " + GOAL + ".", True),
    (r"x \text{ is not free in it, so it holds.}", False),
]

ALT = ("Top: a derivation tree. The first premise is there exists x such that P of x and Q of x. The second premise is "
       "derived inside a dashed box: from the discharged assumption P of x and Q of x, labelled 1, two branches give P "
       "of x and Q of x, then there exists x P of x and there exists x Q of x, and conjunction introduction joins them. "
       "Existential elimination with label 1 gives the conclusion. Below: the same proof in six lines; lines 2 to 5, "
       "from 'let x be such that' to the conjunction, are in a dashed box.")

H_IN = 2.85


SZ = "footnotesize"
DY = 0.52


@figure("f2-fnd-exists-elim", size=(FULL, H_IN), alt=ALT)
def exists_elim(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = F.measure(TREE, SZ)
    x0, y0 = (W - m["w"]) / 2, H - 0.5 - F.height(m)
    F.draw(c, m, x0, y0, SZ)
    o, k = m["kids"][1]
    c.rounded_rect(x0 + o - 0.12, y0 + F.ROW - 0.24, x0 + o + k["w"] + 0.08, y0 + F.ROW + F.height(k) + 0.3, 0.2,
                   color="accent", width=0.6, dash="dashed")
    texts = [f"{i + 1}.\\ " + s for i, (s, _) in enumerate(LINES)]
    lw = max(F.T.width(t, SZ) for t in texts)
    x = (W - lw) / 2 - 0.2
    top = y0 - 0.75
    for i, t in enumerate(texts):
        c.label((x + 0.2, top - i * DY), t, pos="right", size=SZ, gap=0)
    c.rounded_rect(x, top - 4 * DY - 0.25, x + lw + 0.4, top - DY + 0.25, 0.2, color="accent", width=0.6,
                   dash="dashed")
