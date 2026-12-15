"""F2, Chapter 3, fig:pnd-cut. Derivations compose: a derivation of p from p and q is put in place of the leaf p of
a derivation of p and r. The result derives p and r from p and q, r. This is the proof of the transitivity of
derivability.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

LEFT = T.rule("andI", T.conj(p, r), T.hyp(p), T.hyp(r))
MID = T.rule("andE1", p, T.hyp(T.conj(p, q)))
RIGHT = T.rule("andI", T.conj(p, r), T.rule("andE1", p, T.hyp(T.conj(p, q))), T.hyp(r))
assert T.check(LEFT) == [(p, 0), (r, 0)]
assert T.check(MID) == [(T.conj(p, q), 0)]
assert T.check(RIGHT) == [(T.conj(p, q), 0), (r, 0)]
assert RIGHT["sub"][0] == MID and RIGHT["sub"][1] == LEFT["sub"][1]
LEFT["sub"][0]["col"] = "accent"
MID["col"] = MID["sub"][0]["col"] = "accent"
RIGHT["sub"][0]["col"] = RIGHT["sub"][0]["sub"][0]["col"] = "accent"

ALT = ("Three derivation trees in a row. First: from the assumptions p and r, and introduction gives p and r; the "
       "leaf p is in colour. Second, after a plus sign: from p and q, and elimination gives p, in colour. Third, "
       "after an arrow: the second tree is put in place of the leaf p of the first, so that p and q gives p, and "
       "with r, and introduction gives p and r. The first tree shows p, r derive p and r; the second shows p and q "
       "derives p; the third shows p and q, r derive p and r.")


def col(d):
    return d.get("col", "ink")


@figure("f2-pnd-cut", size=(FULL, 1.25), alt=ALT)
def cut(c):
    W, H = (FULL - 0.12) * 2.54, (1.25 - 0.12) * 2.54
    c.view(0, W, 0, H)
    ms = [T.measure(d) for d in (LEFT, MID, RIGHT)]
    under = [r"p, r \vdash p \wedge r", r"p \wedge q \vdash p", r"p \wedge q, r \vdash p \wedge r"]
    xs = [W * 0.14, W * 0.43, W * 0.8]
    for m, xc, u in zip(ms, xs, under):
        T.draw_tree(c, m, xc - m["w"] / 2, 1.0, col)
        c.label((xc, 0.35), u, pos="center", size="small", color="muted")
    c.label(((xs[0] + xs[1]) / 2, 1.0 + T.ROW / 2), "+", pos="center")
    c.arrow(((xs[1] + xs[2]) / 2 - 0.6, 1.0 + T.ROW / 2), ((xs[1] + xs[2]) / 2 + 0.3, 1.0 + T.ROW / 2))
