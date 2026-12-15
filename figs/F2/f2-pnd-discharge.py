"""F2, Chapter 3, fig:pnd-discharge. Two derivations that show what a label does. Left: the assumption p is
discharged by the rule ->I with label 1, and the assumption q stays open, so the tree derives p -> (p and q) from q.
Right: the rule ->I with label 2 discharges no assumption, which the rules allow.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

LEFT = T.rule("impI", T.imp(p, T.conj(p, q)), T.rule("andI", T.conj(p, q), T.hyp(p, 1), T.hyp(q, 0)), label=1)
RIGHT = T.rule("impI", T.imp(p, T.imp(q, p)), T.rule("impI", T.imp(q, p), T.hyp(p, 1), label=2), label=1)
assert T.check(LEFT) == [(q, 0)]
assert T.check(RIGHT) == []


def color_of(d):
    return "accent" if d["rule"] == "hyp" and not d.get("closed") else "ink"


ALT = ("Two derivation trees. Left: the assumptions p, labelled 1, and q give p and q by and introduction; then "
       "implication introduction with label 1 gives p implies (p and q). The assumption p is in brackets, since it "
       "is discharged; q is drawn in colour and has no brackets, since it stays open. The tree derives p implies "
       "(p and q) from q. Right: from the assumption p, labelled 1, implication introduction with label 2 gives q "
       "implies p, although no assumption carries label 2; implication introduction with label 1 then gives p "
       "implies (q implies p), with no open assumption.")


@figure("f2-pnd-discharge", size=(FULL, 1.45), alt=ALT)
def discharge(c):
    W, H = (FULL - 0.12) * 2.54, (1.45 - 0.12) * 2.54
    c.view(0, W, 0, H)
    for k, (d, words) in enumerate(((LEFT, r"q \text{ is open: } q \vdash p \to (p \wedge q)"),
                                    (RIGHT, r"\text{label 2 discharges nothing}"))):
        m = T.measure(d)
        xc = W * (0.25 + 0.5 * k)
        y0 = 0.9 + (H - 0.9 - T.tree_height(m)) / 2
        T.draw_tree(c, m, xc - m["w"] / 2, y0, color_of)
        c.label((xc, 0.35), words, pos="center", size="small", color="muted")
    c.segment((W / 2, 0.1), (W / 2, H - 0.1), color="light", width=0.4)
