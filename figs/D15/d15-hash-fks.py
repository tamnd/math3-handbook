"""D15, Chapter 3, fig:hash-fks. The two-level table of ex:hash-fks-small for the keys 2, 4, 5, 15, 18, 30 of
Fredman, Komlós and Szemerédi, with p = 31 and n = 6. The first level is x -> ((2x) mod 31) mod 6. A cell with b keys
gets b^2 slots and the function x -> ((a x) mod 31) mod b^2, with a = 1 for cell 4 and a = 3 for cell 5.

The program checks the cells, the sum of squares 10 < 24, and that the second-level functions are one to one.
"""

from mhb.figlib import figure, style, tint

P, N = 31, 6
KEYS = [2, 4, 5, 15, 18, 30]
TOP = {i: [x for x in KEYS if (2 * x % P) % N == i] for i in range(N)}
assert TOP == {0: [15], 1: [], 2: [4], 3: [], 4: [2, 5], 5: [18, 30]}
assert sum(len(v) ** 2 for v in TOP.values()) == 10 < 4 * N
A = {0: 1, 2: 1, 4: 1, 5: 3}
SLOTS = {}
for i, ks in TOP.items():
    if ks:
        s = len(ks) ** 2
        row = [None] * s
        for x in ks:
            j = (A[i] * x % P) % s
            assert row[j] is None
            row[j] = x
        SLOTS[i] = row
assert SLOTS[4] == [None, 5, 2, None] and SLOTS[5] == [30, None, None, 18]
for a in (1, 2):
    assert (a * 18 % P) % 4 == (a * 30 % P) % 4

ALT = ("A row of six first-level cells numbered 0 to 5. Arrows go down from cells 0, 2, 4 and 5 to second-level "
       "tables. Cells 0 and 2 have one slot each, holding 15 and 4. Cell 4 has four slots, slots 0 to 3 from left "
       "to right, with 5 in slot 1 and 2 in slot 2, and the label a equal to 1. Cell 5 has four slots, with 30 in "
       "slot 0 and 18 in slot 3, and the label a equal to 3. Cells 1 and 3 are empty and have no second table.")


def box(c, x, y, text, used=True):
    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", 0.7) if used else None,
              color="ink", width=style.AXIS)
    if text:
        c.label((x + 0.5, y + 0.5), text, pos="center", size="footnotesize")


POS = {0: 0.0, 2: 4.2, 4: 6.0, 5: 10.6}


@figure("d15-hash-fks", size=(4.25, 1.9), aspect="equal", alt=ALT)
def draw(c):
    gap = 2.1
    for i in range(N):
        box(c, i * gap, 3, "", used=bool(TOP[i]))
        c.label((i * gap + 0.5, 4), str(i), pos="above", size="footnotesize", gap=1.5)
    for i, row in SLOTS.items():
        x0 = POS[i]
        c.arrow((i * gap + 0.5, 3), (x0 + len(row) / 2, 1.05), width=style.CTRL)
        for j, v in enumerate(row):
            box(c, x0 + j, 0, "" if v is None else str(v), used=v is not None)
        if len(row) > 1:
            c.label((x0 + len(row) / 2, 0), rf"a={A[i]}", pos="below", size="footnotesize", gap=2)
