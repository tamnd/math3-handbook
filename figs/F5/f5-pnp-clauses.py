"""F5, Chapter 14, fig:pnp-clauses. The clauses of the cell x = 1 of the run of fig:pnp-tableau.

Left, the window of row 1 at the cells 0, 1, 2 and the cell 1 of row 2 that the local rule gives. Right, the clause
(c) of that window, and the numbers of clauses of one cell: (a) 1 + s(s - 1)/2, (c) of an inner cell for one step
g^3(1 + 3q), and (c) of the cells 0 and T, g^2(1 + 2q). The program computes the window and its value with the
mirror of tableau.go in f5pnp, and counts the clauses by listing the windows with at most one head.
"""

from f5pnp import PARITY, PARITY_STATES, PARITY_SYMBOLS, local_rule, rows, window_counts

from mhb.figlib import FULL, figure, style, tint

R = rows(PARITY, "E", "1011", 5)
L, C, RR = R[1][0], R[1][1], R[1][2]
F = local_rule(PARITY, L, C, RR, False)
assert (L, C, RR, F) == ((None, "1"), ("O", "0"), (None, "1"), (None, "0")) and R[2][1] == F
g, q = len(PARITY_SYMBOLS), len(PARITY_STATES)
s = g * (q + 1)
A, INNER, EDGE = window_counts(PARITY_STATES, PARITY_SYMBOLS)
assert (g, q, s) == (3, 3, 12)
assert (A, INNER, EDGE) == (1 + s * (s - 1) // 2, g ** 3 * (1 + 3 * q), g * g * (1 + 2 * q)) == (67, 270, 63)

ALT = ("Left: three cells of row 1, holding 1, 0 with the head in state O, and 1, and below the middle one the "
       "cell of row 2, holding 0 without the head. Right: the clause not z for (1, 0, (-, 1)) or not z for (1, 1, "
       "(O, 0)) or not z for (1, 2, (-, 1)) or z for (2, 1, (-, 0)). Below it three counts: 67 clauses (a) for each "
       "cell, 270 clauses (c) for each inner cell and step, 63 for the cells 0 and T.")

CW, RH = 0.55, 0.34


def cell(c, x0, y, sy, p=None):
    if p is not None:
        c.path([(x0, y), (x0 + CW, y), (x0 + CW, y - RH), (x0, y - RH)], closed=True, color=None,
               fill=tint("accent", 0.7))
        c.label((x0 + CW * 0.32, y - RH / 2), rf"\mathtt{{{sy}}}", pos="center", size="footnotesize")
        c.label((x0 + CW * 0.72, y - RH / 2), rf"\mathit{{{p}}}", pos="center", size="scriptsize", color="accent")
    else:
        c.label((x0 + CW / 2, y - RH / 2), rf"\mathtt{{{sy}}}", pos="center", size="footnotesize")
    c.path([(x0, y), (x0 + CW, y), (x0 + CW, y - RH), (x0, y - RH)], closed=True, color="ink", width=style.CTRL)


def name(p, a):
    return rf"({p if p else '-'}, {a})"


@figure("f5-pnp-clauses", size=(FULL, 1.6), alt=ALT)
def clauses(c):
    for i, (p, a) in enumerate((L, C, RR)):
        cell(c, i * CW, 1.2, a, p)
        c.label((CW * (i + 0.5), 1.25), str(i), pos="above", size="scriptsize", color="muted")
    cell(c, CW, 1.2 - RH - 0.3, F[1], F[0])
    c.arrow((1.5 * CW, 1.2 - RH - 0.02), (1.5 * CW, 1.2 - RH - 0.28), width=0.6, color="accent")
    c.label((-0.08, 1.2 - RH / 2), "t = 1", pos="left", size="scriptsize", color="muted")
    c.label((-0.08, 1.2 - 1.5 * RH - 0.3), "t = 2", pos="left", size="scriptsize", color="muted")
    lit = [rf"\neg z_{{1, {x}, {name(*v)}}}" for x, v in enumerate((L, C, RR))] + [rf"z_{{2, 1, {name(*F)}}}"]
    c.label((2.2, 1.05), r" \vee ".join(lit), pos="right", size="footnotesize")
    c.text((2.2, 0.62), f"(a) for each cell: ${A}$ clauses", pos="right", size="footnotesize")
    c.text((2.2, 0.32), f"(c) for each inner cell and step: ${INNER}$", pos="right", size="footnotesize")
    c.text((2.2, 0.02), f"(c) for the cells $0$ and $T$: ${EDGE}$", pos="right", size="footnotesize")
