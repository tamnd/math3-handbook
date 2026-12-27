"""F13, Chapter 4, fig:gent-opening. The derivation of the sentence of Section 4.1 with the rule of induction and a cut.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13focl", pathlib.Path(__file__).with_name("f13-focl-rules.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

S = T.step
LEFT = S(r"D, \ 0 + z = z", r"\mathrm{induction}",
         S(r"D, \ 0 + 0 = 0", dots=True),
         S(r"D, \ 0 + y \ne y, \ 0 + S(y) = S(y)", dots=True))
RIGHT = S(r"0 + z \ne z, \ S(0 + z) = S(z)", r"\mathrm{ax}")
TREE = S(r"D, \ \forall x \; S(0 + x) = S(x)", r"\forall",
         S(r"D, \ S(0 + z) = S(z)", r"\mathrm{cut}", LEFT, RIGHT))
assert T.sequents(TREE) == 6 and "z" not in LEFT["kids"][0]["seq"] + LEFT["kids"][1]["seq"]

HI = 1.45
ALT = ("A derivation as a tree. At the bottom stands D, for all x S(0 + x) = S(x). Above it stands D, S(0 + z) = S(z). It "
       "comes from a cut with two premises. The right premise 0 + z not equal z, S(0 + z) = S(z) is an axiom. The left "
       "premise D, 0 + z = z comes from the rule of induction. Its premises are D, 0 + 0 = 0 and D, 0 + y not equal y, 0 "
       "+ S(y) = S(y). An arrow goes up from the level of the cut and ends at the line of the "
       "induction, with the word: stuck.")


@figure("f13-gent-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = T.measure(TREE)
    T.draw(c, m, (W - m["w"]) / 2, 0.3)
    low, y = 0.3 + 1.5 * T.ROW, 0.3 + 2.5 * T.ROW
    x = (W - m["w"]) / 2 + m["kids"][0][0] + 0.9
    c.arrow((x + 0.6, low), (x + 0.6, y - 0.06), color="accent", width=1.2)
    c.text((x + 0.5, (low + y) / 2 - 0.12), "stuck", pos="left", size="footnotesize", color="accent", gap=0)
