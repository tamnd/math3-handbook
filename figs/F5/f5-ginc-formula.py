"""F5, Chapter 9, fig:ginc-formula. The parts of Graph_P for the addition program, with their atoms B.

The program counts the atoms B of alg:ginc-sigma-one for ADD: Init has 1 + 4 (registers 0 to 3), a step of inc has
1 + 3 + 2 * 3 and a step of dec has 1 + 5 + 2 * 3, the halt has no step, and Fin has the 2 halting numbers 7 and 8
plus the output. The total is 76, as Count gives in the test TestFormula.
"""

from f5ginc import atoms, halting
from f5kit import ADD, show

from mhb.figlib import FULL, figure, tint

INIT, STEPS, FIN = atoms(ADD)
assert INIT == 5 and FIN == 3 and halting(ADD) == [7, 8]
assert STEPS == [12, 10, 12, 12, 10, 12, None]
TOTAL = INIT + sum(s for s in STEPS if s) + FIN
assert TOTAL == 76

ALT = ("A tree. The root is exists c exists d exists t, over a conjunction with three children: Init with 5 atoms, "
       "for all s < t over a disjunction, and Fin with 3 atoms. The disjunction has six children, the steps of the "
       "instructions 1 to 6: dec(1, 4) with 12 atoms, inc(0) with 10, dec(3, 1) with 12, dec(2, 7) with 12, inc(0) "
       "with 10 and dec(3, 4) with 12. The halt, instruction 7, has no step. The total is 76 atoms.")


@figure("f5-ginc-formula", size=(FULL, 2.0), alt=ALT)
def formula(c):
    c.view(-0.4, 11.4, -3.2, 0.5)
    root, conj = (5.5, 0.2), (5.5, -0.55)
    c.label(root, r"\exists c \, \exists d \, \exists t", pos="center", size="scriptsize")
    c.segment((5.5, 0.02), (5.5, -0.4), color="muted", width=0.4)
    c.label(conj, r"\wedge", pos="center", size="small")
    kids = [((1.3, -1.35), r"\mathrm{Init}\colon 5"), ((5.5, -1.35), r"\forall s < t \, \bigvee_j"),
            ((9.7, -1.35), r"\mathrm{Fin}\colon 3")]
    for p, t in kids:
        c.segment((5.5, -0.7), (p[0], p[1] + 0.18), color="muted", width=0.4)
        hl = "Init" in t or "Fin" in t
        c.label(p, t, pos="center", size="scriptsize", color="accent" if hl else "ink")
    steps = [(j + 1, n) for j, n in enumerate(STEPS) if n]
    for k, (j, n) in enumerate(steps):
        x = 1.0 + 1.9 * k
        c.segment((5.5, -1.55), (x, -2.2), color="muted", width=0.4)
        c.rounded_rect(x - 0.85, -2.85, x + 0.85, -2.2, 0.08, color="light", width=0.5,
                       fill=tint("accent", 0.9) if n == 12 else None)
        c.label((x, -2.38), rf"{j}\colon \mathrm{{{show(ADD[j - 1]).split('(')[0]}}}" + "(" +
                show(ADD[j - 1]).split("(")[1], pos="center", size="tiny")
        c.label((x, -2.68), str(n), pos="center", size="scriptsize", color="accent")
    c.label((11.3, 0.2), rf"\text{{total }} {TOTAL}", pos="left", size="scriptsize", color="accent")
