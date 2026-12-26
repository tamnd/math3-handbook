"""D14, Chapter 6, fig:ckts-squaring. Three squarings of the table of a path with eight vertices."""

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 8
TABLES = [np.eye(N, dtype=int) + np.eye(N, k=1, dtype=int)]
for _ in range(3):
    TABLES.append((TABLES[-1] @ TABLES[-1] > 0).astype(int))
for j, m in enumerate(TABLES):
    assert all(m[u, v] == (0 <= v - u <= 2 ** j) for u in range(N) for v in range(N))
assert [int(m[0].sum()) for m in TABLES] == [2, 3, 5, 8]

ALT = ("Four square tables with eight rows and eight columns, named M 0, M 1, M 2 and M 3. In M 0 the diagonal and the "
       "line right of it are filled. In M 1 the squares up to two places right of the diagonal are filled, and in "
       "M 2 up to four places. In M 3 all squares on and above the diagonal are filled. Below the diagonal "
       "everything is empty. The filled squares of the first row are darker: 2, 3, 5 and 8 squares. Arrows between "
       "the tables have the text square.")


@figure("d14-ckts-squaring", size=(FULL, 1.9), alt=ALT)
def squaring(c):
    s, step = 0.25, 3.1
    for j, m in enumerate(TABLES):
        x0 = j * step
        for u in range(N):
            for v in range(N):
                if m[u, v]:
                    x, y = x0 + v * s, -u * s
                    c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color=None,
                              fill="accent" if u == 0 else tint("accent", 0.55))
        for k in range(N + 1):
            c.segment((x0 + k * s, 0), (x0 + k * s, -N * s), width=0.3, color="muted")
            c.segment((x0, -k * s), (x0 + N * s, -k * s), width=0.3, color="muted")
        c.label((x0 + N * s / 2, 0.02), f"M_{j}", pos="above")
        if j < 3:
            c.arrow((x0 + N * s + 0.15, -1), (x0 + step - 0.15, -1), width=0.8)
            c.text((x0 + (N * s + step) / 2, -1), "square", pos="above", size="footnotesize", color="muted")
    c.view(-0.1, 3 * step + 2.1, -2.1, 0.45)
