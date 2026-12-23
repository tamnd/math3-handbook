"""G12, Chapter 9, fig:wint-pattern.

The eight patterns with the top row (2, 1, 0) in four groups by the second row, with the weight below each one.

The program lists the patterns from the inequalities, and checks the sizes 2, 3, 1, 2 of the groups and the weights against
the products of e_i with e_j wedge e_k: 3 x 3 = 8 + 1 for U(3).
"""

from collections import Counter

from mhb.figlib import FULL, figure

TOP = (2, 1, 0)
GROUPS = []
for p in (2, 1):
    for q in (1, 0):
        GROUPS.append(((p, q), [m for m in range(p, q - 1, -1)]))
assert [len(ms) for _, ms in GROUPS] == [2, 3, 1, 2]


def weight(p, q, m):
    return (m, p + q - m, 3 - p - q)


WEIGHTS = Counter(weight(p, q, m) for (p, q), ms in GROUPS for m in ms)
tensor = Counter()
for i in range(3):
    for pair in ((0, 1), (0, 2), (1, 2)):
        tensor[tuple((k == i) + (k in pair) for k in range(3))] += 1
tensor[(1, 1, 1)] -= 1                  # the determinant
assert WEIGHTS == tensor and WEIGHTS[(1, 1, 1)] == 2
STEP, PAD, H = 1.0, 0.1, 1.32
ALT = ("Four boxes. They hold two, three, one and two triangles of numbers with the top row 2 1 0. The title of each box is "
       "V(2, 1), V(2, 0), V(1, 1) or V(1, 0), and below each triangle stands a weight.")


@figure("g12-wint-pattern", size=(FULL, 3.0), alt=ALT)
def picture(c):
    wide = 5 * STEP + 5 * PAD
    for row, groups in enumerate((GROUPS[:2], GROUPS[2:])):
        y = -row * (H + 0.2)
        width = sum(len(ms) * STEP + 2 * PAD for _, ms in groups) + PAD
        x = (wide - width) / 2
        for (p, q), ms in groups:
            w = len(ms) * STEP + 2 * PAD
            c.rounded_rect(x, y - H, x + w, y, 0.08, color="muted", width=0.6)
            c.label((x + w / 2, y - 0.15), rf"V({p}, {q})", pos="center", color="accent", size="footnotesize")
            for i, m in enumerate(ms):
                u = x + PAD + (i + 0.5) * STEP
                for j, line in enumerate((TOP, (p, q), (m,))):
                    for k, v in enumerate(line):
                        c.label((u + 0.36 * (k - (len(line) - 1) / 2), y - 0.42 - 0.22 * j), str(v), pos="center")
                c.label((u, y - H + 0.15), "({}, {}, {})".format(*weight(p, q, m)), pos="center", color="muted",
                        size="footnotesize")
            x += w + PAD
