"""P5, Chapter 5, fig:srcd-register. The width register for w = 5 before and after a letter.

The program computes the pieces with the counts 5, 2, 1 and the sum 8, and the two doublings after the letter b.
"""

from mhb.figlib import FULL, figure, tint

COUNTS, A, W = {"a": 5, "b": 2, "c": 1}, 23, 5
T = sum(COUNTS.values())
ENDS, total = [0], 0
for n in COUNTS.values():
    total += n
    ENDS.append(A * total // T)
assert T == 2 ** (W - 2) and ENDS == [0, 14, 20, 23]
AFTER = [ENDS[2] - ENDS[1]]
while AFTER[-1] < 2 ** (W - 1):
    AFTER.append(2 * AFTER[-1])
assert AFTER == [6, 12, 24]
S, TALL, GAP = 0.32, 0.5, 0.85                               # the scale, and the height and distance of the rows


def bar(c, x0, x1, y, fill):
    c.polygon([(S * x0, y), (S * x1, y), (S * x1, y + TALL), (S * x0, y + TALL)], color="ink", width=0.8, fill=fill)


ALT = ("Four bars that start at 0 on a scale from 0 to 32. The first bar ends at 23 and has the pieces a from 0 to 14, b from "
       "14 to 20 and c from 20 to 23, with b shaded. The next bars end at 6, 12 and 24. The words at the left are A = 23, "
       "letter b: A = 6, doubling: A = 12 and doubling: A = 24. A dashed line at 16 crosses the rows, and only the first and the last "
       "bar reach it.")


@figure("p5-srcd-register", size=(FULL, 2.4), alt=ALT)
def register(c):
    for i, x in enumerate(COUNTS):
        bar(c, ENDS[i], ENDS[i + 1], 0.0, tint("accent", 0.6) if x == "b" else None)
        x0 = max(ENDS[i], 16) if x == "b" else ENDS[i]        # keep the label of b clear of the dashed line
        c.label((S * (x0 + ENDS[i + 1]) / 2, TALL / 2), rf"{x}{{:}}\,{ENDS[i + 1] - ENDS[i]}", pos="center",
                size="footnotesize")
    c.label((-0.2, TALL / 2), f"A = {A}", pos="left", size="footnotesize")
    for i, v in enumerate(AFTER, 1):
        bar(c, 0, v, -GAP * i, tint("accent", 0.6))
        c.text((-0.2, -GAP * i + TALL / 2), f"{'letter $b$' if i == 1 else 'doubling'}: $A = {v}$", pos="left",
               size="footnotesize")
    y = -GAP * 3 - 0.35
    c.segment((0, y), (S * 32, y), color="ink", width=0.7)
    for v in (0, 8, 16, 24, 32):
        c.segment((S * v, y - 0.08), (S * v, y + 0.08), color="ink", width=0.7)
        c.label((S * v, y - 0.08), str(v), pos="below", size="footnotesize")
    c.segment((S * 16, y + 0.08), (S * 16, TALL + 0.3), color="muted", width=0.9, dash="dashed")
