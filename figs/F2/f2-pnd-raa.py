"""F2, Chapter 3, fig:pnd-raa. The law of excluded middle p or not p, derived with the classical rule RAA (left),
beside the same tree with the last step ->I in place of RAA (right). The right tree uses no classical rule and
derives not not (p or not p).
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

EM = T.disj(p, T.neg(p))


def body():
    inner = T.rule("impE", T.BOT, T.hyp(T.neg(EM), 1), T.rule("orI1", EM, T.hyp(p, 2)))
    return T.rule("impE", T.BOT, T.hyp(T.neg(EM), 1),
                  T.rule("orI2", EM, T.rule("impI", T.neg(p), inner, label=2)))


LEFT = T.rule("raa", EM, body(), label=1)
RIGHT = T.rule("impI", T.neg(T.neg(EM)), body(), label=1)
assert T.check(LEFT) == [] and T.check(RIGHT) == []


def rules(d):
    return {d["rule"]} | set().union(*[rules(x) for x in d["sub"]])


assert "raa" in rules(LEFT) and not rules(RIGHT) & {"raa"}

ALT = ("Two derivation trees with the same upper part. From the assumption p, labelled 2, or introduction gives p "
       "or not p; with the assumption not (p or not p), labelled 1, implication elimination gives falsum; "
       "implication introduction with label 2 gives not p; or introduction gives p or not p; with the assumption "
       "labelled 1 again, implication elimination gives falsum. Left: the rule RAA with label 1 gives p or not p. "
       "Right: implication introduction with label 1 gives not not (p or not p). The left tree is classical; the "
       "right tree is intuitionistic.")


@figure("f2-pnd-raa", size=(FULL, 2.2), alt=ALT)
def raa(c):
    W, H = (FULL - 0.12) * 2.54, (2.2 - 0.12) * 2.54
    c.view(0, W, 0, H)
    for k, (d, words) in enumerate(((LEFT, "classical: RAA"), (RIGHT, "intuitionistic: →I"))):
        m = T.measure(d, "footnotesize")
        x = 0.2 + k * W / 2
        xc = x + m["w"] / 2
        T.draw_tree(c, m, x, 0.95, size="footnotesize")
        c.text((xc, 0.3), words, pos="center", size="small", color="muted")
    c.segment((W / 2, 0.1), (W / 2, H - 0.1), color="light", width=0.4)
