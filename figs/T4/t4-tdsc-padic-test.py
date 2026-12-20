"""T4, Chapter 5, fig:tdsc-padic-test.

The covering C_{1,2} of y^2 = x^3 - 4x modulo 8, with roots e = (0, 2, -2). Its equations are u^2 - 2v^2 = 2t^2 and
u^2 - 2w^2 = -2t^2, so 2v^2 = u^2 - 2t^2 and 2w^2 = u^2 + 2t^2. Each cell is a pair (u^2, t^2) of squares modulo 8,
among 0, 1 and 4, and shows the residues of u^2 - 2t^2 and u^2 + 2t^2. A cell is shaded when both lie in {0, 2},
the residues of 2v^2 and 2w^2. Only the cells (0, 0) and (0, 4) are shaded.

The method: the program lists the squares modulo 8 and the residues of 2v^2, fills the table, and checks that the
shaded cells are (0, 0) and (0, 4), both with u and t even.
"""

from mhb.figlib import figure

SQ = sorted({k * k % 8 for k in range(8)})
TWO = sorted({2 * k * k % 8 for k in range(8)})
assert SQ == [0, 1, 4] and TWO == [0, 2]
CELL = {(a, b): ((a - 2 * b) % 8, (a + 2 * b) % 8) for a in SQ for b in SQ}
SHADED = [k for k, (p, q) in CELL.items() if p in TWO and q in TWO]
assert SHADED == [(0, 0), (0, 4)]
assert all(k * k % 8 in (0, 4) for k in range(8) if k % 2 == 0) and all(k * k % 8 == 1 for k in range(1, 8, 2))

ALT = ("A 3 by 3 table. Columns are u^2 = 0, 1, 4 modulo 8 and rows are t^2 = 0, 1, 4. Each cell shows the pair "
       "(u^2 - 2t^2, u^2 + 2t^2) modulo 8: row 0 reads (0, 0), (1, 1), (4, 4); row 1 reads (6, 2), (7, 3), (2, 6); "
       "row 4 reads (0, 0), (1, 1), (4, 4). The cells in column 0 of rows 0 and 4 are shaded.")


@figure("t4-tdsc-padic-test", size=(3.4, 2.3), aspect="equal", alt=ALT)
def padic(c):
    c.view(-1.5, 4.7, -0.2, 3.9)
    w, h = 1.5, 1.0
    for i, a in enumerate(SQ):
        c.label((i * w + w / 2, 3 * h), str(a), pos="above")
        for j, b in enumerate(SQ):
            x0, y0 = i * w, (2 - j) * h
            box = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
            if (a, b) in SHADED:
                c.region(box, color="accent", k=0.6)
            c.polygon(box, color="muted", width=0.5)
            p, q = CELL[(a, b)]
            c.label((x0 + w / 2, y0 + h / 2), rf"({p}, {q})", pos="center")
    for j, b in enumerate(SQ):
        c.label((0, (2 - j) * h + h / 2), str(b), pos="left")
    c.label((1.5 * w, 3 * h + 0.45), r"u^2 \bmod 8", pos="above", size="footnotesize")
    c.label((-0.45, 1.5 * h), r"t^2", pos="left", size="footnotesize")
