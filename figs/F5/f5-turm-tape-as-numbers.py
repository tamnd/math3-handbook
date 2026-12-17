"""F5, Chapter 2, fig:turm-tape-as-numbers. The tape of a Turing machine as two numbers.

For thm:turm-regm-simulates the symbols are the digits 0 (the blank), 1, 2, and the tape is cut at the head. The cells
left of the head, read from the head outward, are the base-3 digits of a number L, lowest digit first; the cells from
the head on, read the same way, are the digits of R. The head reads a = R mod 3. A step that writes b and moves right
gives L' = 3L + b and R' = (R - a + b) div 3. The program computes L and R of both tapes from the cells and checks
the two formulas.
"""

from f5kit import tape_row

from mhb.figlib import FULL, figure

BEFORE = {-2: 1, -1: 2, 0: 1, 1: 0, 2: 2}
AFTER = {-2: 1, -1: 2, 0: 2, 1: 0, 2: 2}


def halves(cells, h):
    lo, hi = min(cells), max(cells)
    left = sum(cells.get(h - 1 - i, 0) * 3 ** i for i in range(h - lo))
    right = sum(cells.get(h + i, 0) * 3 ** i for i in range(hi - h + 1))
    return left, right


L, R = halves(BEFORE, 0)
L2, R2 = halves(AFTER, 1)
a, b = R % 3, 2
assert (L, R) == (5, 19) and a == 1
assert L2 == 3 * L + b and R2 == (R - a + b) // 3 and (L2, R2) == (17, 6)

ALT = ("Two tapes over the cells -3 to 3. Above, the tape 1 2 [1] 0 2 with the head on the middle 1: the cells left "
       "of the head give L = 5, the cells from the head on give R = 19, and the head reads R mod 3 = 1. Below, after "
       "writing 2 and moving right, the tape 1 2 2 [0] 2 gives L = 17 = 3 times 5 plus 2 and R = 6 = (19 - 1 + 2) "
       "div 3.")


def row(c, y, cells, h, x0, cw, rh):
    syms = [str(cells[p]) if p in cells else "" for p in range(-3, 4)]
    tape_row(c, x0, y, syms, cw, rh, head=h + 3)


@figure("f5-turm-tape-as-numbers", size=(FULL, 2.1), alt=ALT)
def tape_as_numbers(c):
    cw, rh, x0 = 0.34, 0.3, 1.6
    row(c, 1.9, BEFORE, 0, x0, cw, rh)
    c.brace((x0 + 3 * cw - 0.02, 1.55), (x0 + 1 * cw + 0.02, 1.55), amplitude=3)
    c.label((x0 + 2 * cw, 1.38), rf"L = {L}", pos="center", size="footnotesize")
    c.brace((x0 + 6 * cw - 0.02, 1.55), (x0 + 3 * cw + 0.02, 1.55), amplitude=3)
    c.label((x0 + 4.5 * cw, 1.38), rf"R = {R}", pos="center", size="footnotesize")
    c.label((x0 + 7 * cw + 0.15, 1.75), rf"\text{{reads }} a = R \bmod 3 = {a}", pos="right", size="footnotesize")
    c.label((x0 + 7 * cw + 0.15, 1.1), r"\text{writes } b = 2,\ \text{moves right}", pos="right",
            size="footnotesize", color="accent")
    row(c, 0.95, AFTER, 1, x0, cw, rh)
    c.brace((x0 + 4 * cw - 0.02, 0.6), (x0 + 1 * cw + 0.02, 0.6), amplitude=3)
    c.label((x0 + 2.5 * cw, 0.43), rf"L' = {L2}", pos="center", size="footnotesize")
    c.brace((x0 + 6 * cw - 0.02, 0.6), (x0 + 4 * cw + 0.02, 0.6), amplitude=3)
    c.label((x0 + 5 * cw, 0.43), rf"R' = {R2}", pos="center", size="footnotesize")
    c.label((x0 + 7 * cw + 0.15, 0.8), r"L' = 3L + b,\quad R' = (R - a + b) \operatorname{div} 3", pos="right",
            size="footnotesize")
    for p in range(-3, 4):
        c.label((x0 + (p + 3.5) * cw, 1.95), str(p), pos="above", size="scriptsize", color="muted")
