"""F5, Chapter 2, fig:turm-multitape. Three tapes as one tape with six tracks.

Above, a machine with three tapes, each with its own head. Below, the one tape of thm:turm-multitape: between a left
end marker and a right end marker, each cell is a column that holds the symbol of each tape at that position and, on
a second track, a dot if the head of that tape is there. The program builds the columns from the three tapes and
checks that each tape and each head can be read back from its two tracks.
"""

from f5kit import BLANK, tape_row

from mhb.figlib import FULL, figure

TAPES = ["0110_", "01___", "1____"]
HEADS = [2, 0, 3]
COLS = [tuple(x for i in range(3) for x in (TAPES[i][p], "•" if HEADS[i] == p else "")) for p in range(5)]
for i in range(3):
    assert "".join(col[2 * i] for col in COLS) == TAPES[i]
    assert [p for p, col in enumerate(COLS) if col[2 * i + 1]] == [HEADS[i]]

ALT = ("Above, three tapes holding 0110, 01 and 1, with their heads on cells 2, 0 and 3. Below, one tape whose "
       "cells are split into six tracks, two for each tape: the symbols of tape i and, under them, a dot in the "
       "column of the head of tape i. End markers frame the columns on the left and on the right.")


def tex(ch):
    return "" if ch == BLANK else ch


@figure("f5-turm-multitape", size=(FULL, 2.7), alt=ALT)
def multitape(c):
    cw, rh, x0 = 0.32, 0.26, 1.2
    for i in range(3):
        y = 2.8 - i * 0.36
        c.label((x0 - 0.15, y - rh / 2), rf"\text{{tape }}{i + 1}", pos="left", size="footnotesize")
        tape_row(c, x0 + cw, y, [tex(ch) for ch in TAPES[i]], cw, rh, head=HEADS[i])
    c.arrow((x0 + 0.5 * cw, 1.7), (x0 + 0.5 * cw, 1.4), color="muted")
    c.label((x0 + 0.5 * cw - 0.1, 1.55), r"\text{as one tape}", pos="left", size="small", color="accent")
    th = 0.2
    y_top, xs = 1.35, x0
    for p in range(-1, 6):
        x = xs + (p + 1) * cw
        if p in (-1, 5):
            c.path([(x, y_top), (x + cw, y_top), (x + cw, y_top - 6 * th), (x, y_top - 6 * th)], closed=True,
                   color="light", width=0.4)
            c.label((x + cw / 2, y_top - 3 * th), r"\triangleright" if p < 0 else r"\triangleleft", pos="center",
                    size="footnotesize")
            continue
        col = COLS[p]
        for r in range(6):
            y = y_top - r * th
            fill = None
            c.path([(x, y), (x + cw, y), (x + cw, y - th), (x, y - th)], closed=True, color="light", width=0.4,
                   fill=fill)
            if r % 2 == 0 and col[r] != BLANK:
                c.label((x + cw / 2, y - th / 2), rf"\mathtt{{{col[r]}}}", pos="center", size="scriptsize")
            if r % 2 == 1 and col[r]:
                c.label((x + cw / 2, y - th / 2), r"\bullet", pos="center", size="scriptsize", color="accent")
        c.path([(x, y_top), (x, y_top - 6 * th)], color="ink", width=0.5)
    for r in range(3):
        c.path([(xs + cw, y_top - 2 * r * th), (xs + 6 * cw, y_top - 2 * r * th)], color="ink", width=0.5)
        c.label((xs + 7 * cw + 0.1, y_top - (2 * r + 0.5) * th), rf"\text{{symbols of tape }}{r + 1}", pos="right",
                size="scriptsize")
        c.label((xs + 7 * cw + 0.1, y_top - (2 * r + 1.5) * th), rf"\text{{head of tape }}{r + 1}", pos="right",
                size="scriptsize", color="accent")
    c.path([(xs + cw, y_top - 6 * th), (xs + 6 * cw, y_top - 6 * th)], color="ink", width=0.5)
    c.path([(xs + 6 * cw, y_top), (xs + 6 * cw, y_top - 6 * th)], color="ink", width=0.5)
