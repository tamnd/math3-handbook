"""F13, Chapter 2, fig:focl-midsequent. A derivation with the step for and at the end, and the same steps in the order that
the midsequent theorem gives."""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13focl", pathlib.Path(__file__).with_name("f13-focl-rules.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
S = T.step


def branch(t):
    return S(f"H, P({t})", r"\exists", S(f"H_{t}, P({t})", r"\vee",
                                         S(f"\\neg P({t}), P({t})", r"\mathrm{ax}")))


G = r"P(c) \wedge P(d)"
BEFORE = S("H, " + G, r"\wedge", branch("c"), branch("d"))
AFTER = S("H, " + G, r"\exists,\ d",
          S("H, H_d, " + G, r"\exists,\ c",
            S("H_c, H_d, " + G, r"\wedge",
              *(S(f"H_{t}, P({t})", r"\vee", S(f"\\neg P({t}), P({t})", r"\mathrm{ax}")) for t in "cd"),
              col="accent")))
assert T.height(BEFORE) == 3 and T.height(AFTER) == 4

ALT = ("Two derivations of H, P(c) and P(d). Left: two branches, one for c and one for d. Each goes from an axiom by a "
       "step for or and a step for exists to H, P(c) or H, P(d), and the rule for and joins them at the end. Right: the "
       "two branches end with H sub c, P(c) and H sub d, P(d), the rule for and joins them to the marked midsequent "
       "H sub c, H sub d, P(c) and P(d), and two steps for exists, with the terms c and d, come last.")


@figure("f13-focl-midsequent", size=(FULL, 1.75), alt=ALT)
def midsequent(c):
    W, H = (FULL - 0.12) * 2.54, (1.75 - 0.12) * 2.54
    c.view(0, W, 0, H)
    a, b = (T.measure(d, gap=0.3) for d in (BEFORE, AFTER))
    T.draw(c, a, 0.1, 0.3)
    x = W - 0.1 - b["w"]
    T.draw(c, b, x, 0.3)
    mw, y = b["kids"][0][1]["kids"][0][1]["cw"], 0.3 + 2 * T.ROW
    c.rounded_rect(x + b["cx"] - mw / 2 - 0.04, y - 0.2, x + b["cx"] + mw / 2 + 0.04, y + 0.2, 0.1, color="accent",
                   width=0.8)
