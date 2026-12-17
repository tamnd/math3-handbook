"""F5, Chapter 1, fig:rgm-counting. The table of the programs P_e and the diagonal function (thm:rgm-uncomputable-exists).

Row e lists the program P_e with the number e and its outputs on the inputs 0 to 3 and on e itself; an arrow up
means that the run never halts. The diagonal function d gives 1 where P_e(e) is 0 and gives 0 elsewhere, so d differs
from the function of each row at the input e. The program decodes each P_e from e, runs it, and proves each "never
halts" by a repeated configuration; it also checks that d(e) differs from P_e(e) on every row.
"""

from f5kit import halted, program_of, show, table, trace

from mhb.figlib import FULL, figure, tint

ROWS = list(range(10)) + [22, 24]
XS = [0, 1, 2, 3]


def value(p, x):
    tr = trace(p, x, limit=500)
    if halted(p, tr[-1]):
        return tr[-1][1][0]
    assert len(set(tr)) < len(tr)       # a configuration repeats, so the run never halts
    return None


TAB = {e: [value(program_of(e), x) for x in XS + [e]] for e in ROWS}
D = {e: 1 if TAB[e][-1] == 0 else 0 for e in ROWS}
assert all(D[e] != TAB[e][-1] for e in ROWS)
assert TAB[22] == [None] * 5 and TAB[24] == [0, 1, 1, 1, 1]
assert [show(i) for i in program_of(24)] == ["dec(1, 0)", "inc(0)"]

ALT = ("A table with a row for each e from 0 to 9 and for e = 22 and 24. The columns are e, the program P_e, its "
       "outputs on 0, 1, 2, 3, its output on e, and d(e). The column P_e(e) is shaded. Row 22 is the loop dec(0, 1), "
       "with an arrow up in every column; row 24 is dec(1, 0), inc(0), with outputs 0, 1, 1, 1 and 1.")


def cell(v):
    return r"\uparrow" if v is None else str(v)


@figure("f5-rgm-counting", size=(FULL, 3.1), alt=ALT)
def counting(c):
    head = ["e", r"P_e", r"P_e(0)", r"P_e(1)", r"P_e(2)", r"P_e(3)", r"P_e(e)", r"d(e)"]
    rows = [head]
    for e in ROWS:
        prog = r"\text{empty}" if e == 0 else r",\ ".join(r"\mathrm{" + show(i).split("(")[0] + "}"
                                                          + ("(" + show(i).split("(")[1] if "(" in show(i) else "")
                                                          for i in program_of(e))
        rows.append([str(e), prog] + [cell(v) for v in TAB[e]] + [str(D[e])])
    rows.insert(11, [r"\vdots"] + [""] * 7)
    widths = [0.4, 1.5, 0.55, 0.55, 0.55, 0.55, 0.6, 0.5]
    c.view(-0.1, 5.4, -3.85, 0.05)
    table(c, 0.0, 0.0, widths, 0.27, rows,
          shade=lambda i, j: tint("accent", 0.85) if j == 6 and i > 0 and rows[i][0] != r"\vdots" else
          (tint("accent", 0.93) if j == 7 and i > 0 and rows[i][0] != r"\vdots" else None))
