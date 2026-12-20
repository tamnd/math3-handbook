"""F7, Chapter 9, fig:cic-nested. The nested type of rose trees and the mutual pair that Lean checks in its place.

NESTED is the declaration of Section 9.3, LIST the constructors of List, and MUTUAL the pair built from them as in
def:cic-nested: each constructor of List with its parameter set to Rose and List Rose replaced by RoseList. REC is the
number of minor premises in what `#check @Rose.rec` prints in Lean 4.36.0; the program checks that it is one for
Rose.node and one for each constructor of List.
"""

from f7cic import fits, ktex

from mhb.figlib import FULL, figure

NESTED = ["inductive Rose", "| node : List Rose → Rose"]
LIST = {"nil": "List α", "cons": "α → List α → List α"}
MUTUAL = ["mutual", "inductive Rose", "| node : RoseList → Rose", "inductive RoseList"]
for name, ty in LIST.items():
    MUTUAL.append(f"| {name} : " + ty.replace("List α", "RoseList").replace("α", "Rose"))
assert MUTUAL[-2:] == ["| nil : RoseList", "| cons : Rose → RoseList → RoseList"]
REC = 3
assert REC == 1 + len(LIST)
MAPS = [("φ", "RoseList → List Rose"), ("ψ", "List Rose → RoseList")]

H = 1.85
XL, XR = 0.1, 2.75
assert all(fits(ktex(s), XR - XL - 0.2) for s in NESTED) and all(fits(ktex(s), FULL - XR - 0.1) for s in MUTUAL)
ALT = ("Left, the nested declaration: inductive Rose, with one constructor node from List Rose to Rose. An arrow "
       "goes to the right, to the mutual declaration that Lean checks in its place: Rose with node from RoseList to "
       "Rose, and RoseList with nil, of type RoseList, and cons, from Rose and RoseList to RoseList. Under the nested "
       "declaration, the maps phi from RoseList to List Rose and psi back, which send nil to nil and cons to cons.")


@figure("f7-cic-nested", size=(FULL, H), alt=ALT)
def nested(c):
    c.view(0, FULL, 0, H)
    dy = 0.22
    top = H - 0.2
    c.text((XL, top), "nested", pos="right", size="scriptsize", color="muted")
    for i, s in enumerate(NESTED):
        c.label((XL, top - 0.3 - i * dy), ktex(s), pos="right", gap=0, size="footnotesize", color="series1")
    c.text((XR, top), "mutual", pos="right", size="scriptsize", color="muted")
    for i, s in enumerate(MUTUAL):
        col = "series2" if "RoseList" in s and not s.startswith("| node") else "ink"
        c.label((XR, top - 0.3 - i * dy), ktex(s), pos="right", gap=0, size="footnotesize", color=col)
    for i, (name, ty) in enumerate(MAPS):
        g = r"\varphi" if name == "φ" else r"\psi"
        c.label((XL, top - 0.95 - i * dy), g + " : " + ktex(ty), pos="right", gap=0, size="footnotesize",
                color="series2")
    c.text((XL, top - 0.95 - 2 * dy), "nil to nil, cons to cons", pos="right", size="scriptsize", color="muted")
    c.arrow((XR - 0.75, top - 0.3 - dy / 2), (XR - 0.15, top - 0.3 - dy / 2), color="ink", width=0.6)
