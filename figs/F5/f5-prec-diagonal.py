"""F5, Chapter 3, fig:prec-diagonal. The table f_e(x) of the terms of arity 1, with its diagonal changed.

Row e lists the values on 0 to 6 of the e-th term of arity 1 in the order of codes: zero, succ, proj^1_1,
zero(zero), succ(zero), zero(succ), succ(succ), with the codes 1, 2, 76, 88, 150, 297, 462. The diagonal d(e) = f_e(e)
+ 1 differs from row e at the column e. The program decodes the numbers in order (f5kit.p_unary, after Unary of
examples/F5/prec), evaluates the terms, and checks that d differs from each row.
"""

from f5kit import p_eval, p_unary, table

from mhb.figlib import FULL, figure, tint

TERMS = p_unary(7)
assert [e for e, _ in TERMS] == [1, 2, 76, 88, 150, 297, 462]
VAL = [[p_eval(t, x) for x in range(7)] for _, t in TERMS]
D = [VAL[e][e] + 1 for e in range(7)]
assert D == [1, 3, 3, 1, 2, 1, 9] and all(D[e] != VAL[e][e] for e in range(7))

NAMES = [r"\operatorname{zero}", r"\operatorname{succ}", r"\operatorname{proj}^1_1",
         r"\operatorname{zero} \circ \operatorname{zero}", r"\operatorname{succ} \circ \operatorname{zero}",
         r"\operatorname{zero} \circ \operatorname{succ}", r"\operatorname{succ} \circ \operatorname{succ}"]

ALT = ("A table with rows f_0 to f_6, the terms zero, succ, proj 1 1, zero after zero, succ after zero, zero after "
       "succ and succ after succ, with their codes 1, 2, 76, 88, 150, 297, 462, and columns x = 0 to 6. The diagonal "
       "cells are shaded: 0, 2, 2, 0, 1, 0, 8. A last row d gives 1, 3, 3, 1, 2, 1, 9, each one more than the "
       "diagonal cell above it.")


@figure("f5-prec-diagonal", size=(FULL, 2.6), alt=ALT)
def diagonal(c):
    head = ["e", r"f_e", r"\text{code}"] + [f"x = {x}" for x in range(7)]
    rows = [head] + [[str(e), NAMES[e], str(TERMS[e][0])] + [str(v) for v in VAL[e]] for e in range(7)]
    rows.append(["", r"d(x)", ""] + [str(v) for v in D])
    c.view(-0.05, 6.45, -2.75, 0.05)
    table(c, 0.0, 0.0, [0.35, 1.35, 0.6] + [0.58] * 7, 0.3, rows,
          shade=lambda i, j: tint("accent", 0.8) if 1 <= i <= 7 and j == i + 2 else
          (tint("accent", 0.9) if i == 8 and j >= 3 else None))
