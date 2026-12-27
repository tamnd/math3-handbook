"""F13, Chapter 2, fig:focl-herbrand. The derivation of ex:focl-two-terms, with the terms of the two exists steps, and the
Herbrand disjunction that they give."""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13focl", pathlib.Path(__file__).with_name("f13-focl-rules.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
S = T.step

A2 = r"D, \ P(f(c)), \ \neg P(f(c)) \vee P(f(f(c)))"
DER = S("D", r"\exists,\ \text{term } c",
        S(r"D, \ \neg P(c) \vee P(f(c))", r"\vee",
          S(r"D, \ P(f(c))", r"\exists,\ \text{term } f(c)",
            S(A2, r"\vee", S(r"D, \ P(f(c)), \ \neg P(f(c))", r"\mathrm{ax}", lab="muted"), lab="muted")),
          lab="muted"))
assert T.height(DER) == 4

ALT = ("Left: a derivation of D with one branch. From the end up: D by a step for exists with the term c; D, not P(c) or "
       "P(f(c)) by a step for or; D, P(f(c)) by a step for exists with the term f(c); D, P(f(c)), not P(f(c)) or "
       "P(f(f(c))) by a step for or; and the axiom D, P(f(c)), not P(f(c)). The two terms are marked. Right: arrows from "
       "the two steps for exists to the instances P(c) implies P(f(c)) and P(f(c)) implies P(f(f(c))), which are joined "
       "by or.")


@figure("f13-focl-herbrand", size=(FULL, 1.75), alt=ALT)
def herbrand(c):
    W, H = (FULL - 0.12) * 2.54, (1.75 - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = T.measure(DER)
    T.draw(c, m, 0.1, 0.35)
    ys = [0.35 + T.ROW / 2, 0.35 + 2.5 * T.ROW]
    for y, t in zip(ys, (r"P(c) \to P(f(c))", r"P(f(c)) \to P(f(f(c)))")):
        c.label((W - 2.1, y), t, pos="center", size="small", color="accent")
    c.label((W - 2.1, sum(ys) / 2), r"\vee", pos="center", size="small")
    c.arrow((m["cx"] + 2.7, ys[0]), (W - 3.6, ys[0]), color="muted")
    c.arrow((m["cx"] + 4.4, ys[1]), (W - 4.0, ys[1]), color="muted")
