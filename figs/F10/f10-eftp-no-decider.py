"""F10, Chapter 11, fig:eftp-no-decider. The diagonal argument against a decider.

The rows and the columns are elements a_0, ..., a_3 and a supposed decider d. The cell in row a and column b holds
a b: tt, ff, or a dash when a b has no value. A decider must give d b = tt when b b = ff, and d b = ff otherwise, so its
row is the diagonal changed. The program fills a sample table, builds the row of d from the diagonal, and checks that
no value of d d, including no value at all, fits the rule at the cell (d, d).
"""

from mhb.figlib import FULL, figure, tint

NAMES = ["a_0", "a_1", "a_2", "a_3"]
TABLE = [["ff", "tt", "-", "ff"],
         ["tt", "tt", "ff", "-"],
         ["-", "ff", "ff", "tt"],
         ["tt", "-", "tt", "-"]]
DIAG = [TABLE[i][i] for i in range(4)]
DROW = ["tt" if v == "ff" else "ff" for v in DIAG]
for i in range(4):
    assert (DROW[i] == "tt") == (TABLE[i][i] == "ff")
    assert DROW[i] != TABLE[i][i] or TABLE[i][i] not in ("tt", "ff")


def fits(v):
    """Can d d have the value v (or no value, v = '-') and still follow the rule at b = d?"""
    want = "tt" if v == "ff" else "ff"
    return v == want


assert not any(fits(v) for v in ("tt", "ff", "-"))

ALT = ("A table with rows a0, a1, a2, a3, d and the same columns. In the first four rows, each cell in the "
       "columns a0 to a3 holds tt, ff or a dash for no value, and the cells in column d are empty. The cells on the "
       "diagonal are shaded. The row of d holds tt where the diagonal holds ff and "
       "ff elsewhere. The cell in row d and column d holds a question mark: if d d were ff it would have to be tt, "
       "and if d d were tt or had no value it would have to be ff.")


def cell(v):
    return "-" if v == "-" else "\\mathsf{" + v + "}"


@figure("f10-eftp-no-decider", size=(FULL * 0.62, 2.1), aspect="auto", alt=ALT)
def no_decider(c):
    c.view(-1.0, 5.2, -0.2, 5.8)
    heads = NAMES + ["d"]
    for j, h in enumerate(heads):
        c.label((j + 0.5, 5.45), h, pos="center", size="scriptsize")
        c.label((-0.45, 4.5 - j), h, pos="center", size="scriptsize")
    for i in range(5):
        for j in range(5):
            y0 = 4 - i
            diag = i == j
            c.path([(j, y0), (j + 1, y0), (j + 1, y0 + 1), (j, y0 + 1)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.75) if diag else None)
            if i < 4 and j < 4:
                v = cell(TABLE[i][j])
            elif i == 4 and j < 4:
                v = cell(DROW[j])
            elif i == 4 and j == 4:
                v = "?"
            else:
                v = ""
            if v:
                c.label((j + 0.5, y0 + 0.5), v, pos="center", size="scriptsize")
