"""F14, Chapter 2, fig:mlch-strictify. The square of functors in the proof of the strictification theorem.

(a) The functor Λ from C to the module endofunctors, and the value at I on the right. (b) The same square for one
object A. The program checks the square in a small model: the monoid of integers modulo 5 under multiplication, where
Λ(a) is the map x → ax and the value at the unit gives a back.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram

M = range(5)
LAM = {a: tuple(a * x % 5 for x in M) for a in M}
assert all(LAM[a][1] == a for a in M)
assert all(LAM[a][x * y % 5] == LAM[a][x] * y % 5 for a in M for x in M for y in M)

ALT = ("Two squares. Left: the functor Lambda goes from C on the upper left to E(C) on the upper right. The left arrow "
       "goes down to C and is the identity, the right arrow goes down to C and takes the value at I, and the lower side "
       "is an equality sign. Right, for one object: A goes to the pair of A times blank and alpha, this goes down to A "
       "times I, and the isomorphism rho leads from there to A.")


@figure("f14-mlch-strictify", size=(FULL, 1.95), alt=ALT)
def strictify(a):
    d = Diagram(a, size="normalsize", label_size="footnotesize")
    d.obj("C", (0.0, 2.0), r"\mathcal{C}")
    d.obj("E", (2.7, 2.0), r"\mathcal{E}(\mathcal{C})", color="accent")
    d.obj("C1", (0.0, 0.0), r"\mathcal{C}")
    d.obj("C2", (2.7, 0.0), r"\mathcal{C}")
    d.arr("C", "E", r"\Lambda", color="accent")
    d.arr("C", "C1", "1", side="right")
    d.arr("E", "C2", r"(F, \gamma) \mapsto F(I)")
    a.label((1.35, 0.0), "=", pos="center", size="normalsize")
    d.obj("A", (6.0, 2.0), "A")
    d.obj("L", (9.0, 2.0), r"(A \otimes -, \, \alpha)", color="accent")
    d.obj("A1", (6.0, 0.0), "A")
    d.obj("AI", (9.0, 0.0), r"A \otimes I")
    d.half["AI"] = (0.36, 0.17)
    d.arr("A", "L", r"\Lambda", color="accent")
    d.arr("A", "A1", "1", side="right")
    d.arr("L", "AI", r"\text{value at } I", side="left")
    d.arr("AI", "A1", r"\rho_A")
