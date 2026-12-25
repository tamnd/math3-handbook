"""F14, Chapter 2, fig:mlch-module-functor. The two rules for the structure maps γ of a module endofunctor.

(a) Two ways from ((FX)Y)Z to F(X(YZ)). (b) The rule for the unit. The program gives each arrow as a rule on nested
terms, where ("F", t) stands for F applied to t, and checks the source and the target of each arrow.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram

F = lambda t: ("F", t)
gam = lambda t: F((t[0][1], t[1])) if t[0][0] == "F" else None
al = lambda t: (t[0][0], (t[0][1], t[1]))
O = {"A": ((F("X"), "Y"), "Z"), "B": (F(("X", "Y")), "Z"), "C": F((("X", "Y"), "Z")), "D": F(("X", ("Y", "Z"))),
     "E": (F("X"), ("Y", "Z")), "U": (F("X"), "I"), "V": F(("X", "I")), "W": F("X")}
assert (gam(O["A"][0]), "Z") == O["B"] and gam(O["B"]) == O["C"] and F(al(O["C"][1])) == O["D"]
assert al(O["A"]) == O["E"] and gam(O["E"]) == O["D"]
assert gam(O["U"]) == O["V"] and F(O["V"][1][0]) == O["W"] and O["U"][0] == O["W"]

ALT = ("Two diagrams. Left, a pentagon: the upper way from ((FX)Y)Z goes by gamma times 1 to F(XY) Z, by gamma to "
       "F((XY)Z) and by F(alpha) to F(X(YZ)); the lower way goes by alpha to (FX)(YZ) and by gamma to F(X(YZ)). Right, "
       "a triangle: from (FX)I by gamma down to F(XI) and by F(rho) to FX, and directly by rho to FX.")


@figure("f14-mlch-module-functor", size=(FULL, 2.0), alt=ALT)
def module_functor(a):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("A", (0.0, 2.0), "((FX)Y)Z")
    d.obj("B", (2.6, 2.0), "F(XY) \\, Z")
    d.obj("C", (5.2, 2.0), "F((XY)Z)")
    d.obj("D", (5.2, 0.0), "F(X(YZ))")
    d.obj("E", (0.0, 0.0), "(FX)(YZ)")
    d.arr("A", "B", r"\gamma_{X,Y} \otimes 1", offset=0.04)
    d.arr("B", "C", r"\gamma_{XY,Z}", offset=0.04)
    d.arr("C", "D", r"F(\alpha_{X,Y,Z})", side="right")
    d.arr("A", "E", r"\alpha_{FX,Y,Z}", side="left")
    d.arr("E", "D", r"\gamma_{X,YZ}", offset=0.04)
    d.obj("U", (7.7, 2.0), "(FX)I")
    d.obj("V", (7.7, 0.0), "F(XI)")
    d.obj("W", (9.7, 0.0), "FX")
    d.arr("U", "V", r"\gamma_{X,I}", side="right")
    d.arr("V", "W", r"F(\rho_X)", side="right")
    d.arr("U", "W", r"\rho_{FX}")
