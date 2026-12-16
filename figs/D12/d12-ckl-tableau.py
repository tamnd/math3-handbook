"""D12, Chapter 12, fig:ckl-tableau. The tableau of a parity machine on the input 10 for T = 3 steps.

The machine is parity() of examples/D12/sat/sat_test.go: it moves right, switches between the states even and odd on
each 1, and accepts in the state yes when it reaches the blank in the state odd. The program runs it on 10, writes
each configuration as a row of four cells (the head cell holds the state and the symbol), and checks that the last
row holds yes. It marks the window of cell 2 in row 2: the cells 1, 2, 3 of row 1 above it.
"""

from mhb.figlib import FULL, figure, style, tint

DELTA = {("even", "0"): ("even", "0", 1), ("even", "1"): ("odd", "1", 1), ("odd", "0"): ("odd", "0", 1),
         ("odd", "1"): ("even", "1", 1), ("odd", "_"): ("yes", "_", 1)}
T = 3


def rows(word):
    tape, state, head = list(word) + ["_"] * (T + 1 - len(word)), "even", 0
    out = []
    for _ in range(T + 1):
        out.append([(state, s) if j == head else (None, s) for j, s in enumerate(tape)])
        if state in ("yes", "no"):
            continue
        state, tape[head], m = DELTA[(state, tape[head])]
        head += m
    return out


ROWS = rows("10")
assert ROWS[T][3] == ("yes", "_") and [r[j][0] is not None for j, r in enumerate(ROWS)] == [True] * 4
WINDOW = [(1, 1), (1, 2), (1, 3), (2, 2)]
SHOW = {"_": r"\sqcup"}


def tex(cell):
    state, s = cell
    sym = SHOW.get(s, s)
    return sym if state is None else r"\text{" + state + "}," + sym


ALT = ("A table of four rows and four columns. Row 0: even with 1, then 0, blank, blank. Row 1: 1, odd with 0, "
       "blank, blank. Row 2: 1, 0, odd with blank, blank. Row 3: 1, 0, blank, yes with blank. The cells with the "
       "head are shaded. The cells 1, 2, 3 of row 1 and cell 2 of row 2 are outlined in the accent colour as one "
       "window.")

W, Hh = 0.9, 0.38


@figure("d12-ckl-tableau", size=(FULL * 0.8, 2.0), alt=ALT)
def tableau(c):
    for i, row in enumerate(ROWS):
        y = -i * Hh
        c.text((-0.1, y + Hh / 2), f"row {i}", pos="left", size="scriptsize", color="muted")
        for j, cell in enumerate(row):
            head = cell[0] is not None
            c.polygon([(j * W, y), ((j + 1) * W, y), ((j + 1) * W, y + Hh), (j * W, y + Hh)], color="muted",
                      width=style.CTRL, fill=tint("accent", 0.82) if head else "white")
            c.label(((j + 0.5) * W, y + Hh / 2), tex(cell), pos="center", size="scriptsize")
    for j in range(4):
        c.text(((j + 0.5) * W, Hh + 0.12), f"cell {j}", pos="center", size="scriptsize", color="muted")
    y1, y2 = -1 * Hh, -2 * Hh
    c.path([(1 * W, y1 + Hh), (4 * W, y1 + Hh), (4 * W, y1), (3 * W, y1), (3 * W, y2), (2 * W, y2), (2 * W, y1),
            (1 * W, y1)], color="accent", width=style.CURVE, closed=True)
