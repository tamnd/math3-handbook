"""P6, Chapter 3, fig:itof-table. The products of the increments over a step of length h, with their orders.

A table: the rows and the columns are Delta B^i, Delta B^j (i different from j) and h. Each cell names the order of
the product and the limit of its sum over a partition of [0, t]; the cells that add up to the elapsed time are shaded.
The program checks the orders h^{a+b} with the exponent 1/2 for Delta B and 1 for h.
"""

from mhb.figlib import figure

HEAD = [r"\Delta B^i", r"\Delta B^j", "h"]
ORDER = [0.5, 0.5, 1.0]
CELL = [[r"h \to dt", r"\sim h, \to 0", r"h^{3/2} \to 0"],
        [r"\sim h, \to 0", r"h \to dt", r"h^{3/2} \to 0"],
        [r"h^{3/2} \to 0", r"h^{3/2} \to 0", r"h^2 \to 0"]]
for i in range(3):
    for j in range(3):
        o = ORDER[i] + ORDER[j]
        want = {1.0: "h", 1.5: "h^{3/2}", 2.0: "h^2"}[o]
        assert want in CELL[i][j]
assert CELL[0][1] == CELL[1][0] and "dt" in CELL[0][0] and "dt" in CELL[1][1]

ALT = ("A three by three table with the row and column headings delta B i, delta B j and h. The two diagonal cells "
       "for delta B i times delta B i and delta B j times delta B j are shaded and read h, tending to dt. The cells "
       "for delta B i times delta B j read of the order h, tending to 0. The cells with h and an increment read h to "
       "the power three halves, tending to 0, and the cell h times h reads h squared, tending to 0.")

W, H = 1.6, 0.7


@figure("p6-itof-table", size=(3.6, 1.9), alt=ALT)
def table(c):
    for i in range(3):
        for j in range(3):
            x0, y0 = W * (j + 1), -H * (i + 1)
            pts = [(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)]
            if i == j and i < 2:
                c.region(pts, color="series1", k=0.3)
            c.label((x0 + W / 2, y0 + H / 2), CELL[i][j], pos="center", size="footnotesize")
    for k in range(3):
        c.label((W * (k + 1) + W / 2, H / 2), HEAD[k], pos="center")
        c.label((W / 2, -H * (k + 1) + H / 2), HEAD[k], pos="center")
    for k in range(3):
        c.path([(W * (k + 1), -3 * H), (W * (k + 1), H)], color="muted" if k else "ink", width=0.4)
        c.path([(0, -H * k), (4 * W, -H * k)], color="muted" if k else "ink", width=0.4)
