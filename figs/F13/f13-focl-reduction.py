"""F13, Chapter 2, fig:focl-reduction. One cut on a formula with a quantifier, and the derivation after the first step of
the elimination, with two cuts on literals higher up."""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13focl", pathlib.Path(__file__).with_name("f13-focl-rules.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
S = T.step

F, N = r"\forall x \, P(x)", r"\exists x \, \neg P(x)"
CUT = r"\mathrm{cut}"


def ax(t):
    return S(f"P({t}), \\neg P({t})", r"\mathrm{ax}")


BEFORE = S("H, G", CUT + r"\ " + F,
           S("H, " + F, r"\forall", S("H, P(y)", dots=True)),
           S("G, " + N, r"\wedge", S("P(c), " + N, r"\exists", ax("c")), S("P(d), " + N, r"\exists", ax("d"))))
AFTER = S("H, G", r"\wedge", *(S(f"H, P({t})", CUT + f"\\ P({t})", S(f"H, P({t})", dots=True), ax(t)) for t in "cd"))

ALT = ("Two derivations, one below the other. Before: on the left, dots stand for a derivation of H, P(y); the rule for "
       "all gives H, for all x P(x). On the right, the axioms P(c), not P(c) and P(d), not P(d) give, by two steps for "
       "exists and one for and, G, exists x not P(x). A cut on for all x P(x) gives H, G. After: dots stand for "
       "derivations of H, P(c) and of H, P(d). A cut on P(c) with the axiom P(c), not P(c) gives H, P(c), a cut on P(d) "
       "gives H, P(d) in the same way, and the rule for and gives H, G at the end.")


@figure("f13-focl-reduction", size=(FULL, 2.75), alt=ALT)
def reduction(c):
    W, H = (FULL - 0.12) * 2.54, (2.75 - 0.12) * 2.54
    c.view(0, W, 0, H)
    for name, d, y in (("before", BEFORE, 3.75), ("after", AFTER, 0.35)):
        m = T.measure(d)
        T.draw(c, m, 1.3 + (W - 1.3 - m["w"]) / 2, y)
        c.text((0.55, y), name, size="small", color="muted")
    c.segment((0.1, 3.05), (W - 0.1, 3.05), color="light", width=0.5)
