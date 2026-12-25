"""G9, Chapter 9, fig:hcob-plan. The order in which the handles disappear, for n = 8.

Each row has one place for each index 0, ..., 8. A full dot stands for handles that are left before the step. The arrows of
the row show the step. The program does the four steps on the set of the indices and checks that the last row is empty.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 8
STEPS = [[(0, 1), (N, N - 1)], [(1, 3), (N - 1, N - 3)], [(j, j + 1) for j in range(2, N - 3)], [(N - 2, N - 3)]]
ROWS, left = [set(range(N + 1))], set(range(N + 1))
for k, step in enumerate(STEPS):
    left = left - {i for i, _ in step} if k < 3 else set()
    ROWS.append(set(left))
assert ROWS[1] == set(range(1, N)) and ROWS[2] == set(range(2, N - 1)) and ROWS[3] == {N - 3, N - 2} and not ROWS[4]

ALT = ("A table of dots with nine columns, 0 to 8, and five rows. The first row has all dots, the second lacks the "
       "two outer ones, the third lacks two on each side, the fourth has only 5 and 6, the fifth has none. Curved "
       "arrows in the first four rows show which index goes with which: 0 to 1 and 8 to 7 in the first, 1 to 3 and 7 "
       "to 5 in the second, 2 to 3, 3 to 4 and 4 to 5 in the third, and 6 to 5 in the fourth.")


@figure("g9-hcob-plan", size=(FULL, 2.35), alt=ALT)
def plan(ax):
    dy = 0.92
    ax.view(-1.1, N + 0.5, -4 * dy - 0.35, 1.05)
    for i in range(N + 1):
        ax.label((i, 0.55), str(i), pos="above", gap=1)
    for k, row in enumerate(ROWS):
        y = -k * dy
        if k < 4:
            ax.label((-0.75, y), str(k + 1), pos="center", color="ink")
        for i in range(N + 1):
            if i in row:
                ax.point((i, y), color="ink", r=3.0)
            else:
                ax.point((i, y), color="muted", r=1.4, hollow=True)
        if k < 4:
            for i, j in STEPS[k]:
                t = np.linspace(0, np.pi, 41)
                m, r = (i + j) / 2, abs(i - j) / 2
                s = np.sign(j - i)
                h = 0.36 if r < 1 else 0.44
                pts = np.stack([m - s * r * np.cos(t), y + h * np.sin(t)], axis=1)
                keep = np.hypot(pts[:, 0] - i, pts[:, 1] - y) > 0.17
                keep &= np.hypot(pts[:, 0] - j, pts[:, 1] - y) > 0.17
                ax.path(pts[keep], color="series2", width=1.0, arrow="->")
