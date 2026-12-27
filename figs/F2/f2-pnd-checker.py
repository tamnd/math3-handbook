"""F2, Chapter 3, fig:pnd-checker. How Algorithm alg:pnd-check reads the derivation of the axiom H2: from the
conclusion up, each ->I adds its label to the scope, and each leaf looks up its label in the scope of its row.

The program runs the checker on the tree and draws, at the height of each row, the labels in scope there.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

A, B, C = "phi", "psi", "chi"
H1 = T.hyp(T.imp(A, T.imp(B, C)), 1)
TREE = T.rule("impI", T.imp(T.imp(A, T.imp(B, C)), T.imp(T.imp(A, B), T.imp(A, C))),
              T.rule("impI", T.imp(T.imp(A, B), T.imp(A, C)),
                     T.rule("impI", T.imp(A, C),
                            T.rule("impE", C,
                                   T.rule("impE", T.imp(B, C), H1, T.hyp(A, 3)),
                                   T.rule("impE", B, T.hyp(T.imp(A, B), 2), T.hyp(A, 3))),
                            label=3), label=2), label=1)
assert T.check(TREE) == []


def scopes(d, sc, row, out):
    """The scope (label -> formula) in force at each row, counted from the conclusion up."""
    out.setdefault(row, dict(sc))
    if d["rule"] == "impI":
        sc = dict(sc)
        sc[d["label"]] = d["f"][1]
    for x in d["sub"]:
        scopes(x, sc, row + 1, out)
    return out


SC = scopes(TREE, {}, 0, {})
assert SC[0] == {} and SC[3] == {1: T.imp(A, T.imp(B, C)), 2: T.imp(A, B), 3: A}
assert SC[5] == SC[3]


def color_of(d):
    return "accent" if d["rule"] == "hyp" else "ink"


ALT = ("Left: the derivation tree of the axiom H2. The leaves, in colour, are phi implies (psi implies chi) labelled "
       "1, phi labelled 3, phi implies psi labelled 2, and phi labelled 3. Implication elimination twice gives psi "
       "implies chi and psi, then chi. Implication introduction with labels 3, 2 and 1 gives phi implies chi, then "
       "(phi implies psi) implies (phi implies chi), then the axiom. Right: a column headed scope gives, at the "
       "height of each row of the tree, the labels in force there: none at the conclusion, then 1, then 1 and 2, "
       "then 1, 2 and 3 for the rows above. To the right of the column, the three labels with their formulas: 1 is "
       "phi implies (psi implies chi), 2 is phi implies psi, 3 is phi.")


@figure("f2-pnd-checker", size=(FULL, 1.95), alt=ALT)
def checker(c):
    W, H = (FULL - 0.12) * 2.54, (1.95 - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = T.measure(TREE)
    y0 = 0.35
    T.draw_tree(c, m, 0.1, y0, color_of)
    xs = m["w"] + 1.0
    c.segment((xs - 0.4, 0.1), (xs - 0.4, H - 0.1), color="light", width=0.4)
    c.text((xs, y0 + 6 * T.ROW), "scope", pos="right", size="small", color="muted")
    for row in range(6):
        labs = sorted(SC[row])
        s = r"\varnothing" if not labs else r"\{" + ", ".join(map(str, labs)) + r"\}"
        c.label((xs, y0 + row * T.ROW), s, pos="right", size="small", gap=0)
    for i, (k, f) in enumerate(sorted(SC[3].items())):
        c.label((xs + 1.9, y0 + (2 - i) * T.ROW + 1.2), f"{k}\\colon\\ " + T.tex(f), pos="right", size="small", gap=0,
                color="muted")
