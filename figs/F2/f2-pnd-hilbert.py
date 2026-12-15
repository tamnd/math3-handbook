"""F2, Chapter 3, fig:pnd-hilbert. The formula phi -> phi in a Hilbert system takes five lines, two instances of
H1, one of H2 and two steps of modus ponens; in natural deduction it takes one step of ->I.

The program checks each line: an axiom line must be an instance of its scheme, and a modus ponens line i, j must
follow from line i of the form A -> B and line j equal to A.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

F = "phi"
FF = T.imp(F, F)


def is_h1(f):
    return f[0] == "→" and f[2][0] == "→" and f[2][2] == f[1]


def is_h2(f):
    try:
        (_, (_, a, (_, b, c)), (_, (_, a2, b2), (_, a3, c3))) = f
    except (TypeError, ValueError):
        return False
    return a == a2 == a3 and b == b2 and c == c3


LINES = [
    (T.imp(T.imp(F, T.imp(FF, F)), T.imp(T.imp(F, FF), FF)), "H2", None),
    (T.imp(F, T.imp(FF, F)), "H1", None),
    (T.imp(T.imp(F, FF), FF), "MP", (1, 2)),
    (T.imp(F, FF), "H1", None),
    (FF, "MP", (3, 4)),
]
for f, why, src in LINES:
    if why == "H1":
        assert is_h1(f)
    elif why == "H2":
        assert is_h2(f)
    else:
        i, j = src
        assert LINES[i - 1][0] == T.imp(LINES[j - 1][0], f)
ND = T.rule("impI", FF, T.hyp(F, 1), label=1)
assert T.check(ND) == []

ALT = ("Left: five numbered lines in a Hilbert system. Line 1, an instance of axiom H2: (phi implies ((phi implies "
       "phi) implies phi)) implies ((phi implies (phi implies phi)) implies (phi implies phi)). Line 2, an instance "
       "of H1: phi implies ((phi implies phi) implies phi). Line 3, by modus ponens from lines 1 and 2: (phi implies "
       "(phi implies phi)) implies (phi implies phi). Line 4, an instance of H1: phi implies (phi implies phi). Line "
       "5, by modus ponens from lines 3 and 4: phi implies phi. Right: the natural deduction derivation, the "
       "assumption phi labelled 1 and one step of implication introduction with label 1, giving phi implies phi.")


@figure("f2-pnd-hilbert", size=(FULL, 1.8), alt=ALT)
def hilbert(c):
    W, H = (FULL - 0.12) * 2.54, (1.8 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, step = 0.35, 0.8
    wmax = max(T.width(T.tex(f)) for f, _, _ in LINES)
    xr = 7.7
    for i, (f, why, src) in enumerate(LINES):
        y = H - 0.4 - i * step
        c.label((x0, y), str(i + 1), pos="left", size="small", color="muted", gap=0)
        c.label((x0 + 0.25, y), T.tex(f), pos="right", size="small", gap=0)
        lab = r"\mathrm{" + why + "}" + (r"\ %d, %d" % src if src else "")
        c.label((xr, y), lab, pos="right", size="footnotesize", color="accent", gap=0)
    xs = xr + 2.1
    c.segment((xs, 0.15), (xs, H - 0.15), color="light", width=0.4)
    m = T.measure(ND)
    T.draw_tree(c, m, (xs + W) / 2 - m["w"] / 2, (H - T.tree_height(m)) / 2)
