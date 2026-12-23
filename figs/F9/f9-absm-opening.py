"""F9, Chapter 1, fig:absm-opening. The stages V_0 to V_4 as rows of dots, and a pair that is not in V_4.

The dot in column c is the set with Ackermann code c. V_n has the codes below its size, so each row continues the row
below it. The pair {a, b} with a = V_3 and b = {V_2} has a code of at least 16, so it is outside V_4.
"""

from mhb.figlib import FULL, figure

SIZES = [0, 1, 2, 4, 16]
assert all(SIZES[n + 1] == 2 ** SIZES[n] for n in range(4))
V2 = 2 ** SIZES[2] - 1       # the code of V_2 = {0, 1}
A = 2 ** SIZES[3] - 1        # the code of V_3
B = 2 ** V2                  # the code of {V_2}
assert (V2, A, B) == (3, 15, 8)
assert A < 16 and B < 16 and 2 ** A + 2 ** B >= 16   # a and b are in V_4, and {a, b} is not
DX, DY = 0.62, 0.62

ALT = ("Five rows, V_0 to V_4 from the bottom up. V_0 has no dot, V_1 has one, V_2 two, V_3 four and V_4 sixteen. The "
       "dots of a row that are also in the row below are hollow, and the new ones are filled. In the row of V_4 two "
       "dots have a ring, b = {V_2} in the middle and a = V_3 at the right end. Above the row is a hollow square for "
       "the pair {a, b}, joined to the two dots by dashed lines, with the words not in V_4.")


@figure("f9-absm-opening", size=(FULL * 0.95, 2.3), alt=ALT)
def opening(c):
    for n, size in enumerate(SIZES):
        y = n * DY
        c.label((-0.75, y), rf"V_{n}", pos="center", size="footnotesize")
        if size == 0:
            c.text((-0.12, y), "no element", pos="right", size="scriptsize", color="muted")
        for k in range(size):
            c.point((k * DX, y), r=2.0, hollow=k < SIZES[n - 1])
    for k, name in enumerate(["0", "1", r"\{1\}", "2"]):
        c.label((k * DX, 3 * DY), name, pos="below", size="scriptsize", gap=4)
    top = 4 * DY
    px, py = (A + B) / 2 * DX, top + 0.95
    for code, name in ((A, "a"), (B, "b")):
        c.circle((code * DX, top), 0.17, color="accent", width=0.8)
        c.label((code * DX, top), name, pos="below", color="accent", size="footnotesize", gap=7)
        c.segment((code * DX, top + 0.19), (px + (0.11 if code == A else -0.11), py - 0.11), color="muted", width=0.5,
                  dash="dashed")
    s = 0.11
    c.polygon([(px - s, py - s), (px + s, py - s), (px + s, py + s), (px - s, py + s)], color="accent", width=1.0)
    c.label((px + s, py), r"\{a, b\} \notin V_4", pos="right", color="accent", size="footnotesize", gap=4)
