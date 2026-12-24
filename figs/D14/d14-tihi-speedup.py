"""D14, Chapter 1, fig:tihi-speedup. Six cells of the machine M in one cell of the machine M'.

The program checks that a head that starts in the middle block stays inside the three drawn blocks for six steps.
"""

from mhb.figlib import FULL, figure, tint

M = 6
TAPE = "011010" + "110100" + "001011"   # three blocks of the tape of M
POS = 4                                  # the head is on the fourth cell of the middle block
HEAD = M + POS - 1                       # its cell, counted from 0 at the left end of the first block
assert len(TAPE) == 3 * M
assert 0 <= HEAD - M and HEAD + M < 3 * M   # six steps to the left or to the right stay inside the three blocks
BLOCKS = [TAPE[i:i + M] for i in range(0, 3 * M, M)]
assert "".join(BLOCKS) == TAPE

ALT = ("Above, a row of eighteen small cells with the digits 0 and 1. Two thicker lines cut it into three blocks of "
       "six cells, and the middle block is shaded. A small triangle marks the head above the fourth cell of the "
       "middle block, and an arrow with two tips above it goes six cells to the left and six cells to the right. "
       "Below, a row of three wide cells, one below each block. Each holds the six digits of its block as one word, "
       "and the head of the second machine is below the middle cell with the number 4 beside it. Dots at both ends "
       "of the two rows say that the tapes go on.")


@figure("d14-tihi-speedup", size=(FULL, 1.75), alt=ALT)
def speedup(c):
    top, low = 2.6, 0.0
    c.polygon([(M, top), (2 * M, top), (2 * M, top + 1), (M, top + 1)], color=None, fill=tint("accent", 0.8))
    c.polygon([(M, low), (2 * M, low), (2 * M, low + 1), (M, low + 1)], color=None, fill=tint("accent", 0.8))
    for y in (top, top + 1, low, low + 1):
        c.segment((-0.6, y), (3 * M + 0.6, y), width=0.6)
    for i, s in enumerate(TAPE):
        c.label((i + 0.5, top + 0.5), s, pos="center", size="footnotesize")
    for i in range(3 * M + 1):
        c.segment((i, top), (i, top + 1), width=1.2 if i % M == 0 else 0.4)
    for i, w in enumerate(BLOCKS):
        c.label((M * i + M / 2, low + 0.5), w, pos="center")
        c.segment((M * i + 0.3, top - 0.25), (M * i + 0.3, low + 1.25), color="muted", width=0.4, dash="dashed")
        c.segment((M * i + M - 0.3, top - 0.25), (M * i + M - 0.3, low + 1.25), color="muted", width=0.4,
                  dash="dashed")
    for i in range(4):
        c.segment((M * i, low), (M * i, low + 1), width=1.2)
    x = HEAD + 0.5
    c.polygon([(x, top + 1.1), (x - 0.25, top + 1.5), (x + 0.25, top + 1.5)], fill="ink", width=0.4)
    c.arrow((x, top + 1.9), (x - M, top + 1.9), color="accent", width=0.9)
    c.arrow((x, top + 1.9), (x + M, top + 1.9), color="accent", width=0.9)
    c.text((x, top + 1.95), "six steps", pos="above", size="footnotesize")
    x = 1.5 * M
    c.polygon([(x, low - 0.1), (x - 0.25, low - 0.5), (x + 0.25, low - 0.5)], fill="ink", width=0.4)
    c.text((x + 0.3, low - 0.45), "in the state: position 4", pos="right", size="footnotesize")
    for y in (top, low):
        for x in (-1.2, 3 * M + 1.2):
            c.label((x, y + 0.5), r"\dots", pos="center")
    c.label((-2.4, top + 0.5), "M", pos="center")
    c.label((-2.4, low + 0.5), "M'", pos="center")
