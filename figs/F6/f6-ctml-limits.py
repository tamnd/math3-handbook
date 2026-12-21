"""F6, Chapter 13, fig:ctml-limits. IsLimit against HasLimit.

(a) A term of IsLimit t for the product cone t with the vertex X × Y, X = {0, 1}, Y = {0, 1, 2}, in the category of
types. It holds the lift of each cone s; shown for the cone with the vertex S = {0, 1, 2, 3} and the legs n mod 2 and
n mod 3. (b) A proof of HasLimit F holds no data, and limit F is the vertex of a cone chosen by Classical.choice. The
program finds the lift by search over all 6^4 = 1296 maps S → X × Y and checks that it is the only one.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

S, X, Y = range(4), range(2), range(3)
XY = [(x, y) for x in X for y in Y]
lifts = [m for m in product(XY, repeat=len(S)) if all(m[n] == (n % 2, n % 3) for n in S)]
assert len(list(product(XY, repeat=len(S)))) == 1296 and len(lifts) == 1
assert list(lifts[0]) == [(0, 0), (1, 1), (0, 2), (1, 0)]

ALT = ("Left: a cone with vertex the set 0 to 3 at the top, legs mod 2 and mod 3 down to X and Y, the product X times "
       "Y between them, and a dashed coloured arrow, the lift, from the top to the product. Right: the object limit "
       "F with legs to X and Y, and the words chosen by Classical.choice.")


@figure("f6-ctml-limits", size=(FULL, 1.9), panels=2, alt=ALT)
def limits(a, b):
    d = Diagram(a)
    d.obj("S", (0.0, 1.2), r"\{0, 1, 2, 3\}")
    d.obj("P", (0.0, 0.0), r"X \times Y")
    d.obj("X", (-1.4, -1.0))
    d.obj("Y", (1.4, -1.0))
    d.arr("S", "X", r"n \bmod 2", side="right", bend=0.15)
    d.arr("S", "Y", r"n \bmod 3", bend=-0.15)
    d.arr("P", "X", r"\pi_1")
    d.arr("P", "Y", r"\pi_2", side="right")
    d.arr("S", "P", "", color="accent", dash="dashed")
    a.label((0.3, 0.6), r"\mathtt{h.lift\ s}", pos="right", color="accent", size="footnotesize")
    a.caption = r"\texttt{h : IsLimit t} is data"
    e = Diagram(b)
    e.obj("L", (0.0, 0.0), r"\mathtt{limit\ F}")
    e.obj("X", (-1.4, -1.0))
    e.obj("Y", (1.4, -1.0))
    e.arr("L", "X", r"\mathtt{limit.}\pi\ \mathtt{F}", side="right")
    e.arr("L", "Y", "")
    b.text((0.0, 0.6), r"chosen by \texttt{Classical.choice}", size="scriptsize", color="muted")
    b.caption = r"\texttt{HasLimit F} is a proposition"
