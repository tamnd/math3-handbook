"""A15, Chapter 3, fig:schz-averaging. The affine maps ax + b modulo 7 with a = 1, 2, 4, a bad choice and its correction."""

from mhb.figlib import WIDE, figure

COLS = [1, 2, 4]
CHOICE = {1: 0, 2: 1, 4: 5}     # the image of 0 under the chosen map
MEAN = sum(CHOICE.values()) * pow(3, -1, 7) % 7


def difference(a, b):           # d(gT, T) for g = ax + b
    return sum(a * CHOICE[c] + b - CHOICE[a * c % 7] for c in COLS) % 7


FIX = {(a, b) for a in COLS for b in range(7) if difference(a, b) == 0}
assert MEAN == 2 and FIX == {(a, b) for a in COLS for b in range(7) if (a * MEAN + b) % 7 == MEAN} == {(1, 0), (2, 5), (4, 1)}
ALT = ("A table with three columns for a equal to 1, 2 and 4 and seven rows for the image of 0, from 0 at the bottom to 6 at the top. "
       "Circles stand in row 0 of the first column, row 1 of the second and row 5 of the third. A dashed line runs through row 2. "
       "Filled dots stand in row 0 of the first column, inside the circle, in row 5 of the second and in row 1 of the third.")


@figure("a15-schz-averaging", size=(WIDE, 2.7), alt=ALT)
def averaging(c):
    w, h = 1.7, 0.6
    for i in range(4):
        c.segment((i * w, 0), (i * w, 7 * h), color="muted", width=0.5)
    for j in range(8):
        c.segment((0, j * h), (3 * w, j * h), color="muted", width=0.5)
    c.segment((-0.1, (MEAN + 0.5) * h), (3 * w + 0.1, (MEAN + 0.5) * h), color="accent", width=1.1, dash="dashed")
    c.label((3 * w + 0.15, (MEAN + 0.5) * h), r"\frac{0 + 1 + 5}{3} = 2", pos="right", size="small")
    for i, a in enumerate(COLS):
        c.label(((i + 0.5) * w, 7 * h + 0.3), f"a = {a}", pos="center", size="small")
        x = (i + 0.5) * w
        c.circle((x, (CHOICE[a] + 0.5) * h), 0.21, color="ink", width=1.2)
        for f, b in FIX:
            if f == a:
                c.point((x, (b + 0.5) * h), color="accent", r=3.4)
                text = ("" if a == 1 else str(a)) + "x" + (f" + {b}" if b else "")
                c.label((x + (0.24 if CHOICE[a] == b else 0.1), (b + 0.5) * h), text, pos="right", size="scriptsize")
    for b in range(7):
        c.label((-0.3, (b + 0.5) * h), str(b), pos="center", size="small")
