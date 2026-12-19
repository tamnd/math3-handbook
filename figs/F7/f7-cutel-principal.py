"""F7, Chapter 4, fig:cutel-principal. The principal cut on A → B and the three cuts that replace it.

Top, the cut of case 3 of the proof of lem:cutel-cut: d1 ends with R→ from a derivation f1 of Γ, A ⇒ B, and d2
ends with L→ from derivations e1 of Γ, A → B ⇒ A and e2 of Γ, B ⇒ C. Bottom, the three cuts of the proof, in its
order: on A → B between d1 and e1, on A with f1, on B with e2. This is the case "imp" of the principal step of elim
in examples/F7/seq/cut.go. The cuts have a heavier bar and their names in a series colour.
"""

from f7cuho import rule
from f7cutel import draw_sc, layout_sc, sub

from mhb.figlib import FULL, figure

G = r"\Gamma"
AB = r"A \to B"


def cut(f, d, kids):
    return rule(f, r"\mathrm{Cut}\ " + d, kids, color="series1", bold=True)


D1 = rule(rf"{G} \Rightarrow {AB}", r"\mathrm{R}{\to}", [sub(rf"{G}, A \Rightarrow B", "f_1")])
D2 = rule(rf"{G}, {AB} \Rightarrow C", r"\mathrm{L}{\to}",
          [sub(rf"{G}, {AB} \Rightarrow A", "e_1"), sub(rf"{G}, B \Rightarrow C", "e_2")])
TOP = cut(rf"{G} \Rightarrow C", AB, [D1, D2])
BOTTOM = cut(rf"{G} \Rightarrow C", "B", [
    cut(rf"{G} \Rightarrow B", "A", [
        cut(rf"{G} \Rightarrow A", AB, [sub(rf"{G} \Rightarrow {AB}", "d_1"), sub(rf"{G}, {AB} \Rightarrow A", "e_1")]),
        sub(rf"{G}, A \Rightarrow B", "f_1")]),
    sub(rf"{G}, B \Rightarrow C", "e_2")])


def premises(d):
    """The sequents of the derivations named by sub(), from left to right."""
    if d.get("sub"):
        return [(d["sub"], d["f"])]
    return [p for k in d["kids"] for p in premises(k)]


# the bottom uses d1 once and the premises of d1 and d2 once each, with the same sequents as the top
assert sorted(premises(BOTTOM)) == sorted(premises(TOP) + [("d_1", D1["f"])])
MT, MB = layout_sc(TOP), layout_sc(BOTTOM)
assert (MT["depth"], MB["depth"]) == (3, 4)

ROW = 0.34
H = 3.05
ALT = ("Top: a cut on A to B gives Gamma gives C. Its left premise d1, Gamma gives A to B, comes by right arrow from "
       "a derivation f1 of Gamma, A gives B. Its right premise d2, Gamma, A to B gives C, comes by left arrow from "
       "derivations e1 of Gamma, A to B gives A and e2 of Gamma, B gives C. Bottom: a cut on A to B between d1 and "
       "e1 gives Gamma gives A; a cut on A with f1 gives Gamma gives B; a cut on B with e2 gives Gamma gives C. The "
       "cuts are marked.")


@figure("f7-cutel-principal", size=(FULL, H), alt=ALT)
def principal(c):
    c.view(0, FULL, 0, H)
    yt = H - 3 * ROW - 0.05
    xt = (FULL - MT["w"]) / 2
    draw_sc(c, MT, xt, yt, ROW)
    o1, m1 = MT["kids"][0]
    c.label((xt + o1 + m1["cx"] - m1["cw"] / 2 - 0.03, yt + ROW), "d_1", pos="left", size="scriptsize", color="muted",
            gap=3.0)
    o2, m2 = MT["kids"][1]
    c.label((xt + o2 + m2["cx"] + m2["cw"] / 2 + 0.05, yt + ROW), "d_2", pos="right", size="scriptsize",
            color="muted", gap=3.0)
    ya = yt - 0.12
    c.arrow((FULL / 2, ya), (FULL / 2, ya - 0.3), width=0.6)
    yb = 0.15
    xb = (FULL - MB["w"]) / 2
    draw_sc(c, MB, xb, yb, ROW)
