"""F3, Chapter 9, fig:club-ulam-matrix. The Ulam matrix.

Rows n = 0..4, columns alpha = 0..6, one cell for each set A_{alpha, n}. The ultrafilter U picks one cell in each
column, in colour. Two picks, in the columns 0 and 4, lie in row 2: two disjoint sets in U, which is impossible.
"""

from mhb.figlib import FULL, figure, tint

ROWS, COLS = 5, 7
PICK = [2, 0, 3, 1, 2, 4, 0]
assert len(PICK) == COLS and PICK[0] == PICK[4] == 2

ALT = ("A grid of cells with five rows n = 0 to 4, from the bottom, and seven columns alpha = 0 to 6, with dots to the "
       "right and above for more rows and columns. Each cell stands for the set A alpha n. In each column one cell is "
       "in colour. The coloured cells of the columns 0 and 4 are both in row 2, and a double arrow labelled disjoint "
       "joins them.")


@figure("f3-club-ulam-matrix", size=(FULL * 0.8, 2.6), alt=ALT)
def ulam_matrix(c):
    h = 0.4
    for x in range(COLS):
        c.label((x, -0.9), rf"\alpha = {x}", pos="center", size="scriptsize")
        for n in range(ROWS):
            on = PICK[x] == n
            c.rounded_rect(x - h, n - h, x + h, n + h, 0.08, color="accent" if on else "muted", width=0.6 if on else 0.4,
                           fill=tint("accent", 0.6) if on else None)
    for n in range(ROWS):
        c.label((-1.0, n), rf"n = {n}", pos="center", size="scriptsize")
    c.label((COLS - 0.1, 2), r"\cdots", pos="right", color="muted")
    c.label((3, ROWS - 0.3), r"\vdots", pos="above", color="muted")
    c.arrow((0.45, 2), (3.55, 2), both=True, color="accent", width=0.6)
    c.text((2, 2.2), "disjoint", pos="center", size="scriptsize", color="accent", halo=True)
