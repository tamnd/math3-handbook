"""F13, Chapter 2, fig:focl-inversion. A derivation of a conjunction, and the two derivations that inversion makes from
it. A and B stand for literals."""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13focl", pathlib.Path(__file__).with_name("f13-focl-rules.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
S = T.step

N = r"\neg A \vee \neg B"
BOTH = S(r"A \wedge B, \ " + N, r"\wedge", S("A, " + N, r"\vee", S(r"A, \neg A", r"\mathrm{ax}")),
         S("B, " + N, r"\vee", S(r"B, \neg B", r"\mathrm{ax}")))
ONE, TWO = BOTH["kids"]
assert T.height(BOTH) == 2 and T.height(ONE) == T.height(TWO) == 1

ALT = ("Three derivations. Left, of height 2: from the axioms A, not A and B, not B the rule for or gives A, not A or "
       "not B and B, not A or not B, and the rule for and gives A and B, not A or not B. An arrow leads to the two "
       "derivations on the right, each of height 1: the one of A, not A or not B and the one of B, not A or not B.")


@figure("f13-focl-inversion", size=(FULL, 1.35), alt=ALT)
def inversion(c):
    W, H = (FULL - 0.12) * 2.54, (1.35 - 0.12) * 2.54
    c.view(0, W, 0, H)
    ms = [T.measure(d) for d in (BOTH, ONE, TWO)]
    free = W - 0.2 - sum(m["w"] for m in ms) - 1.3
    xs = [0.1, 0.1 + ms[0]["w"] + 1.3 + free / 2]
    xs.append(xs[1] + ms[1]["w"] + free / 2)
    for x, m, h in zip(xs, ms, (2, 1, 1)):
        T.draw(c, m, x, 0.85)
        c.text((x + m["cx"], 0.25), f"height {h}", size="footnotesize", color="muted")
    a = 0.1 + ms[0]["w"]
    c.arrow((a + 0.2, 1.2), (a + 1.1, 1.2), color="muted")
