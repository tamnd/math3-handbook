"""A9, Chapter 6, fig:rtsp-weight-spaces. The nine vectors e_i (x) e_j of C^3 (x) C^3, sorted into columns by weight.

The weight of e_i (x) e_j is eps_i + eps_j. The program counts the vectors of each weight at h = diag(4, 1, -5) and
checks that the six values are different, and that the multiplicities are 1 for 2 eps_i and 2 for eps_i + eps_j.
"""

from mhb.figlib import FULL, figure, tint

H = (4, 1, -5)
COLUMNS = {}
for i in range(3):
    for j in range(3):
        COLUMNS.setdefault(H[i] + H[j], []).append((i, j))
assert sum(H) == 0 and sorted(COLUMNS) == [-10, -4, -1, 2, 5, 8]
ORDER = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
assert [len(COLUMNS[H[i] + H[j]]) for i, j in ORDER] == [1, 1, 1, 2, 2, 2]

ALT = ("Six columns of boxes over a line. Three columns with one box each, 11, 22 and 33, stand over 2 eps_1, 2 eps_2 "
       "and 2 eps_3. Three columns with two boxes each, 12 and 21, 13 and 31, 23 and 32, stand over eps_1 + eps_2, "
       "eps_1 + eps_3 and eps_2 + eps_3.")


@figure("a9-rtsp-weight-spaces", size=(FULL, 1.8), alt=ALT)
def weight_spaces(c):
    w, h = 0.8, 0.55
    c.segment((-0.2, 0), (6 * 1.2, 0), color="muted", width=0.6)
    for k, (i, j) in enumerate(ORDER):
        x = 1.2 * k + 0.1
        for n, (a, b) in enumerate(COLUMNS[H[i] + H[j]]):
            y = 0.06 + n * (h + 0.06)
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
                      fill=tint("accent", 0.8 if i == j else 0.6), color="accent", width=0.6)
            c.label((x + w / 2, y + h / 2), f"{a + 1}{b + 1}", pos="center", size="footnotesize")
        text = rf"2\varepsilon_{i + 1}" if i == j else rf"\varepsilon_{i + 1} + \varepsilon_{j + 1}"
        c.label((x + w / 2, 0), text, pos="below", size="footnotesize")
