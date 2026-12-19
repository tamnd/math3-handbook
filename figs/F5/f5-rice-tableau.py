"""F5, Chapter 7, fig:rice-tableau. The run of BB2 as a one-way machine, as the table that sigma_w describes.

On a one-way machine a move left at cell 0 keeps the head at cell 0. The program runs BB2 that way on the blank tape
and checks that it halts after 4 steps, in the state H on cell 1, with 1 in cells 0 and 1; the two-way run takes 6.
Row t is drawn with the state above the head. The arrows mark the step from t = 2 to t = 3, where the row A, 1 to
1, L, B meets the head at cell 0: the formula for the head at cell 0 gives Q_B(3, 0) and C_1(3, 0) (solid), and
F(2, 0) keeps the other cells (dotted).
"""

from f5kit import BLANK, tm_run
from f5rice import BB2

from mhb.figlib import FULL, figure, tint


def one_way(delta, q, limit=100):
    tape, h, out = {}, 0, []
    out.append((q, dict(tape), h))
    while (q, tape.get(h, BLANK)) in delta and len(out) <= limit:
        b, d, q = delta[(q, tape.get(h, BLANK))]
        tape[h] = b
        h = max(0, h + d)
        out.append((q, dict(tape), h))
    return out


RUN = one_way(BB2, "A")
assert len(RUN) - 1 == 4 and len(tm_run(BB2, "A", "")) - 1 == 6
assert RUN[-1][0] == "H" and RUN[-1][2] == 1 and RUN[-1][1] == {0: "1", 1: "1"}
assert RUN[2][0] == "A" and RUN[2][2] == 0 and RUN[3][0] == "B" and RUN[3][2] == 0
COLS = 4

ALT = ("A table of five rows, t = 0 to 4, and four columns, cells 0 to 3. Row 0: blanks, state A above cell 0. "
       "Row 1: 1 in cell 0, state B above cell 1. Row 2: 1 1, state A above cell 0. Row 3: 1 1, state B above cell "
       "0. Row 4: 1 1, state H above cell 1. A solid arrow goes from cell 0 of row 2 to cell 0 of row 3, and dotted "
       "arrows from cells 1, 2 and 3 of row 2 to the same cells of row 3. On the right of rows 2, 3 and 4: "
       "Q_A(2, 0) and C_1(2, 0); Q_B(3, 0) and C_1(3, 0); Q_H(4, 1) and C_1(4, 1), so eta holds.")

CW, RH, TH = 0.5, 0.55, 0.32     # cell width, row height, tape height


def sym(a):
    return r"\sqcup" if a == BLANK else a


@figure("f5-rice-tableau", size=(FULL, 2.4), alt=ALT)
def tableau(c):
    c.view(-0.6, 6.4, -RH * len(RUN) - 0.05, 0.45)
    for x in range(COLS):
        c.label((CW * (x + 0.5), 0.3), str(x), pos="center", size="scriptsize", color="muted")
    for t, (q, tape, h) in enumerate(RUN):
        y = -RH * t - (RH - TH)
        c.label((-0.1, y - TH / 2), f"t = {t}", pos="left", size="scriptsize", color="muted")
        for x in range(COLS):
            fill = tint("accent", 0.8) if x == h else "white"
            c.path([(CW * x, y), (CW * (x + 1), y), (CW * (x + 1), y - TH), (CW * x, y - TH)], closed=True,
                   color="ink", width=0.4, fill=fill)
            c.label((CW * (x + 0.5), y - TH / 2), sym(tape.get(x, BLANK)), pos="center", size="scriptsize")
        c.label((CW * (h + 0.5), y), q, pos="above", size="tiny", color="accent", gap=0.8)
    # the step from t = 2 to t = 3
    for x in range(COLS):
        p = (CW * (x + 0.5) + 0.12, -RH * 2 - (RH - TH) - TH)
        q = (CW * (x + 0.5) + 0.12, -RH * 3 - (RH - TH) + 0.01)
        c.arrow(p, q, color="accent" if x == 0 else "muted", width=0.6 if x == 0 else 0.4,
                dash="solid" if x == 0 else "dotted")
    xr = CW * COLS + 0.4
    rows = {2: r"\mathsf{Q}_A(\bar{2}, 0) \wedge \mathsf{C}_1(\bar{2}, 0)",
            3: r"\mathsf{Q}_B(\bar{3}, 0) \wedge \mathsf{C}_1(\bar{3}, 0)",
            4: r"\mathsf{Q}_H(\bar{4}, \bar{1}) \wedge \mathsf{C}_1(\bar{4}, \bar{1}), \text{ so } \eta"}
    for t, f in rows.items():
        c.label((xr, -RH * t - (RH - TH) - TH / 2), f, pos="right", size="scriptsize",
                color="accent" if t < 4 else "ink")
