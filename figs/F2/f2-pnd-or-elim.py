"""F2, Chapter 3, fig:pnd-or-elim. Proof by cases as a derivation: from (p and q) or (p and r) derive p. Each case
is a branch with its own assumption and its own label; the rule ->E with labels 1, 2 closes both.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

A, B = T.conj(p, q), T.conj(p, r)
B1 = T.rule("andE1", p, T.hyp(A, 1))
B2 = T.rule("andE1", p, T.hyp(B, 2))
D = T.rule("orE", p, T.hyp(T.disj(A, B)), B1, B2, label=(1, 2))
assert T.check(D) == [(T.disj(A, B), 0)]


def tag(d, col):
    d["col"] = col
    for x in d["sub"]:
        tag(x, col)


tag(B1, "series1")
tag(B2, "series3")

ALT = ("A derivation tree. At the top left is the open assumption (p and q) or (p and r). In the middle, in blue, "
       "the first case: the assumption p and q, labelled 1, gives p by and elimination. On the right, in green, the "
       "second case: the assumption p and r, labelled 2, gives p by and elimination. The rule or elimination with "
       "labels 1 and 2 joins the three premises and gives p.")


@figure("f2-pnd-or-elim", size=(WIDE, 1.25), alt=ALT)
def or_elim(c):
    W, H = (WIDE - 0.12) * 2.54, (1.25 - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = T.measure(D)
    y0 = 0.3
    x0 = (W - m["w"]) / 2
    T.draw_tree(c, m, x0, y0, lambda d: d.get("col", "ink"), lab_color="muted")
    yt = y0 + T.tree_height(m) + 0.6
    for (o, k), words, col in zip(m["kids"][1:], ("case 1", "case 2"), ("series1", "series3")):
        c.text((x0 + o + k["cx"], yt), words, pos="center", size="footnotesize", color=col)
