"""F2, Chapter 3, fig:pnd-rule-chart. The introduction and elimination rules of natural deduction in one table, with
the two rules for falsum.

The program checks that each rule is sound in the local sense: under every assignment to phi, psi and chi, if each
premise is true (a premise under a discharged assumption a counts as the implication a -> premise), the conclusion is
true. Chapter 4 turns this check into the soundness theorem.
"""

import importlib.util
import itertools
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

PHI, PSI, CHI = "phi", "psi", "chi"


def leaf(f, disch=None, label=None):
    """A premise: the formula f, below a discharged assumption disch with its label when there is one."""
    d = {"rule": "leaf", "f": f, "label": None, "sub": [], "tex": T.tex(f), "disch": disch}
    if disch is not None:
        d["above"] = [f"[{T.tex(disch)}]^{{{label}}}", r"\vdots"]
    return d


def r(name, f, *subs, label=None):
    return {"rule": name, "f": f, "label": label, "sub": list(subs), "tex": T.tex(f)}


RULES = {
    ("and", "I"): [r("andI", T.conj(PHI, PSI), leaf(PHI), leaf(PSI))],
    ("and", "E"): [r("andE1", PHI, leaf(T.conj(PHI, PSI))), r("andE2", PSI, leaf(T.conj(PHI, PSI)))],
    ("imp", "I"): [r("impI", T.imp(PHI, PSI), leaf(PSI, PHI, 1), label=1)],
    ("imp", "E"): [r("impE", PSI, leaf(T.imp(PHI, PSI)), leaf(PHI))],
    ("or", "I"): [r("orI1", T.disj(PHI, PSI), leaf(PHI)), r("orI2", T.disj(PHI, PSI), leaf(PSI))],
    ("or", "E"): [r("orE", CHI, leaf(T.disj(PHI, PSI)), leaf(CHI, PHI, 1), leaf(CHI, PSI, 2), label=(1, 2))],
    ("bot", "I"): [r("raa", PHI, leaf(T.BOT, T.neg(PHI), 1), label=1)],
    ("bot", "E"): [r("botE", PHI, leaf(T.BOT))],
}

for rules in RULES.values():
    for d in rules:
        for vals in itertools.product((0, 1), repeat=3):
            v = dict(zip((PHI, PSI, CHI), vals))
            prem = [T.value(s["f"] if s["disch"] is None else T.imp(s["disch"], s["f"]), v) for s in d["sub"]]
            if all(prem):
                assert T.value(d["f"], v) == 1, (d["rule"], v)

ROWS = [("and", r"\wedge"), ("imp", r"\to"), ("or", r"\vee"), ("bot", r"\bot")]

ALT = ("A table of the rules of natural deduction, with a row for each of and, implies, or, and falsum, and two "
       "columns, introduction and elimination. And: from phi and psi infer phi and psi; from phi and psi infer phi, or "
       "psi. Implies: from a derivation of psi from the assumption phi, labelled 1, infer phi implies psi and discharge "
       "the label; from phi implies psi and phi infer psi. Or: from phi, or from psi, infer phi or psi; from phi or "
       "psi, a derivation of chi from phi and a derivation of chi from psi, infer chi and discharge both labels. "
       "Falsum: in the introduction column, the rule RAA: from a derivation of falsum from not phi infer phi; in the "
       "elimination column, from falsum infer any phi.")


@figure("f2-pnd-rule-chart", size=(FULL, 3.6), alt=ALT)
def chart(c):
    W, H = (FULL - 0.12) * 2.54, (3.6 - 0.12) * 2.54
    c.view(0, W, 0, H)
    xs = [0.0, 1.1, 1.1 + (W - 1.1) / 2, W]
    heads = H - 0.3
    c.text(((xs[1] + xs[2]) / 2, heads), "introduction", pos="center", color="accent")
    c.text(((xs[2] + xs[3]) / 2, heads), "elimination", pos="center", color="accent")
    c.segment((0, heads - 0.3), (W, heads - 0.3), width=0.5)
    c.segment((xs[2], 0), (xs[2], heads + 0.2), color="light", width=0.5)
    rowh = (heads - 0.3) / 4
    for i, (key, sym) in enumerate(ROWS):
        ytop = heads - 0.3 - i * rowh
        if i:
            c.segment((0, ytop), (W, ytop), color="light", width=0.4)
        c.label((0.4, ytop - rowh / 2), sym, pos="center")
        for j, side in enumerate(("I", "E")):
            ms = [T.measure(d) for d in RULES[(key, side)]]
            total = sum(m["w"] for m in ms) + 0.6 * (len(ms) - 1)
            x = (xs[j + 1] + xs[j + 2]) / 2 - total / 2
            for m in ms:
                y0 = ytop - rowh / 2 - T.tree_height(m) / 2 + 0.05
                T.draw_tree(c, m, x, y0)
                x += m["w"] + 0.6
