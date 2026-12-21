"""F5, Chapter 14, fig:pnp-tableau. The rows R_0, ..., R_5 of Parity on 1011, on the cells 0, ..., 5.

Each cell holds a tape symbol; the cell with the head is shaded and shows the state. The window of fig:pnp-clauses,
the cells 0 to 2 of row 1, is framed, with the cell of row 2 that it determines. The program builds the rows with
the mirror of tableau.go in f5pnp, checks that the local rule maps each row to the next (the claim in the proof of
thm:pnp-bounded-tableau), and that the run halts after 5 steps in H.
"""

from f5pnp import PARITY, next_row, rows

from mhb.figlib import FULL, figure, style, tint

T = 5
R = rows(PARITY, "E", "1011", T)
assert all(next_row(PARITY, R[t]) == R[t + 1] for t in range(T))
HEADS = [next((x, p) for x, (p, _) in enumerate(r) if p is not None) for r in R]
assert HEADS == [(0, "E"), (1, "O"), (2, "O"), (3, "E"), (4, "O"), (3, "H")]
assert ("H", "1") not in PARITY and R[T][3] == ("H", "1")

ALT = ("A grid of 6 rows and 6 columns, rows R_0 to R_5 from top to bottom and cells 0 to 5 from left to right. "
       "Row 0 reads 1 0 1 1 blank blank, and the other rows hold the same symbols. The shaded head moves right one "
       "cell per row in the states E, O, O, E, O, and in row 5 it is back on cell 3 in the state H. The cells 0 to "
       "2 of row 1 and the cell 1 of row 2 are framed.")

CW, RH = 0.55, 0.32


def sym(a):
    return r"\sqcup" if a == "_" else rf"\mathtt{{{a}}}"


@figure("f5-pnp-tableau", size=(FULL * 0.62, 2.3), alt=ALT)
def tableau(c):
    for x in range(T + 1):
        c.label((CW * (x + 0.5), 0.05), str(x), pos="above", size="scriptsize", color="muted")
    for t, row in enumerate(R):
        y = -t * RH
        c.label((-0.08, y - RH / 2), f"R_{t}", pos="left", size="scriptsize", color="muted")
        for x, (p, a) in enumerate(row):
            x0 = CW * x
            if p is not None:
                c.path([(x0, y), (x0 + CW, y), (x0 + CW, y - RH), (x0, y - RH)], closed=True, color=None,
                       fill=tint("accent", 0.7))
                c.label((x0 + CW * 0.32, y - RH / 2), sym(a), pos="center", size="footnotesize")
                c.label((x0 + CW * 0.72, y - RH / 2), rf"\mathit{{{p}}}", pos="center", size="scriptsize",
                        color="accent")
            else:
                c.label((x0 + CW / 2, y - RH / 2), sym(a), pos="center", size="footnotesize")
    for x in range(T + 2):
        c.path([(CW * x, 0), (CW * x, -(T + 1) * RH)], color="light", width=style.CTRL)
    for t in range(T + 2):
        c.path([(0, -t * RH), (CW * (T + 1), -t * RH)], color="light", width=style.CTRL)
    c.path([(0, -RH), (3 * CW, -RH), (3 * CW, -2 * RH), (0, -2 * RH)], closed=True, color="accent", width=0.9)
    c.path([(CW, -2 * RH), (2 * CW, -2 * RH), (2 * CW, -3 * RH), (CW, -3 * RH)], closed=True, color="accent",
           width=0.9)
