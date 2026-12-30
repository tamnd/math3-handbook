"""F10, Chapter 9, fig:cotp-generic. A condition on B x N as a finite part of a 0/1 table.

Rows are four elements b0, ..., b3 of B, and columns the numbers 0, ..., 9. A condition p fills finitely many cells;
the generic subobject is the table that the conditions fill in together, and row b is the new set g(b). The program
checks two density facts that Section 9.4 proves. First, below p there is a condition with a column n where row b0
has 1 and row b1 has 0, so the rows stay apart (here n = 6). Second, for the old set A of the even numbers, below p
there is a condition where row b2 differs from A (here at column 8). Both witnesses are cells outside the domain of p.
"""

from mhb.figlib import FULL, figure

from _cotp import dense_below, extends

ROWS, COLS = 4, 10
P = {(0, 0): 1, (0, 2): 0, (1, 0): 1, (1, 3): 1, (2, 0): 1, (2, 1): 0, (2, 2): 1, (3, 4): 0}
APART = {(0, 6): 1, (1, 6): 0}
DIFF = {(2, 8): 0}
A = {n for n in range(COLS) if n % 2 == 0}

assert not (set(APART) | set(DIFF)) & set(P)
Q = {**P, **APART, **DIFF}
assert extends(Q, P)
assert Q[(0, 6)] == 1 and Q[(1, 6)] == 0
assert (Q[(2, 8)] == 1) != (8 in A) and Q[(2, 8)] == 0
# p itself leaves rows b0 and b1 unseparated and row b2 equal to A where it is defined.
assert all(P[(2, n)] == (1 if n in A else 0) for n in range(COLS) if (2, n) in P)
assert not any((0, n) in P and (1, n) in P and P[(0, n)] != P[(1, n)] for n in range(COLS))


def apart(r):
    return any(r.get((0, n)) == 1 and r.get((1, n)) == 0 for n in range(COLS))


# Density of "rows b0 and b1 differ" below p, on the free cells of columns 5 and 6 of rows 0 and 1.
assert dense_below(P, [(0, 5), (1, 5)], apart, fresh=[(0, 6), (1, 6)])

W = 0.42
ALT = ("A table with four rows labelled b0 to b3 and ten columns labelled 0 to 9. A few cells are filled: dark cells "
       "hold 1 and framed white cells hold 0; the other cells are light grey and empty. Three more cells have a dashed "
       "frame: in column 6, row b0 holds 1 and row b1 holds 0; in column 8, row b2 holds 0 although 8 is even.")


@figure("f10-cotp-generic", size=(FULL * 0.8, 1.9), aspect="auto", alt=ALT)
def generic(c):
    c.view(-0.9, COLS * W + 0.3, -0.45, ROWS * W + 0.45)
    for b in range(ROWS):
        y = (ROWS - 1 - b) * W
        c.label((-0.1, y + W / 2), f"b_{b}", pos="left", size="scriptsize")
        for n in range(COLS):
            x0, x1 = n * W, (n + 1) * W
            box = [(x0, y), (x1, y), (x1, y + W), (x0, y + W)]
            v = Q.get((b, n))
            if v == 1:
                c.polygon(box, fill="accent", color="ink", width=0.5)
            elif v == 0:
                c.polygon(box, fill="white", color="ink", width=0.5)
            else:
                c.polygon(box, fill="light", color="muted", width=0.4)
            if (b, n) in APART or (b, n) in DIFF:
                d = 0.03
                c.path([(x0 + d, y + d), (x1 - d, y + d), (x1 - d, y + W - d), (x0 + d, y + W - d), (x0 + d, y + d)],
                       color="ink", width=1.2, dash="dashed")
            if v is not None:
                c.label(((x0 + x1) / 2, y + W / 2), str(v), pos="center", size="tiny",
                        color="white" if v == 1 else "ink")
    for n in range(COLS):
        c.label(((n + 0.5) * W, ROWS * W), str(n), pos="above", size="tiny", color="muted")
