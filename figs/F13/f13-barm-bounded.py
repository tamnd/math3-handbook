"""F13, Chapter 9, fig:barm-bounded. The recursion f(z) = 3 f(z') + (last digit of z), cut off at the bound 2z.
"""

from mhb.figlib import FULL, figure, tint

F, STEP = {0: 0}, {}
for z in range(1, 16):
    STEP[z] = 3 * F[z // 2] + z % 2
    F[z] = min(STEP[z], 2 * z)
CUT = [z for z in F if z and STEP[z] > 2 * z]
assert CUT == [4, 8, 9, 10, 11, 12, 13, 14, 15]
assert [F[z] for z in range(1, 8)] == [1, 3, 4, 8, 10, 12, 13]
assert [STEP[z] for z in range(8, 16)] == [24, 25, 30, 31, 36, 37, 39, 40]

HI = 2.6
ALT = ("A tree with four rows of boxes. Row one has z equal to 1, row two has 2 and 3, row three has 4 to 7, and row four has 8 to 15. Each box "
       "shows a value and has its number z above it. Row one: 1. Row two: 3, 4. Row three: 8, 10, 12, 13. "
       "Row four: 16, 18, 20, 22, 24, 26, 28, 30. The box of 4 and all boxes of row four are dark, and beside or below the value stands the crossed out "
       "value of the step: 9 for the box of 4, and 24, 25, 30, 31, 36, 37, 39, 40 in row four. The other six boxes are white and have no "
       "crossed out number.")


@figure("f13-barm-bounded", size=(FULL, HI), alt=ALT)
def bounded(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    left, pitch = 1.1, (W - 1.1) / 8

    def at(z):
        row = z.bit_length() - 1
        size = 8 >> row
        return left + pitch * size * (z - (1 << row) + 0.5), H - 0.85 - 1.55 * row

    for z in range(2, 16):
        (x, y), (u, v) = at(z), at(z // 2)
        c.segment((u, v - 0.52), (x, y + 0.68), color="muted", width=0.5)
    for z in range(1, 16):
        x, y = at(z)
        c.label((x, y + 0.48), str(z), pos="center", size="footnotesize", color="muted")
        cut = z in CUT
        c.rounded_rect(x - 0.5, y - 0.48, x + 0.5, y + 0.28, 0.08, width=1.0 if cut else 0.7, color="accent" if cut else "ink",
                       fill=tint("accent", 0.85) if cut else "white")
        c.label((x, y + (0.07 if cut else -0.1)), str(F[z]), pos="center", size="small")
        if cut:
            c.label((x, y - 0.28), str(STEP[z]), pos="center", size="scriptsize", color="muted")
            c.segment((x - 0.2, y - 0.34), (x + 0.2, y - 0.22), color="ink", width=0.7)
    c.label((0.1, H - 0.85 + 0.48), "z", pos="right", size="footnotesize", color="muted", gap=0)
    c.label((0.1, H - 0.95), "f(z)", pos="right", size="footnotesize", gap=0)
