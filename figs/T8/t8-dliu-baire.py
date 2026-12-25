"""T8, Chapter 3, fig:dliu-baire. The parts of U_3, U_4 and U_6 in [0, 1] that come from the denominators q <= 30.

The program merges the intervals around the fractions and checks the lengths 0.821, 0.344 and 0.070 of the parts.
"""

from mhb.figlib import FULL, figure

LAST = 30


def union(n):
    out = []
    parts = sorted({(max(0.0, p / q - q**-n), min(1.0, p / q + q**-n)) for q in range(2, LAST + 1) for p in range(q + 1)})
    for lo, hi in parts:
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


PARTS = {n: union(n) for n in (3, 4, 6)}
for n, want in ((3, 0.821), (4, 0.344), (6, 0.070)):
    assert abs(sum(hi - lo for lo, hi in PARTS[n]) - want) < 0.0006

ALT = ("Three strips over the interval from 0 to 1, for n = 3, 4 and 6. The filled parts belong to intervals around "
       "fractions with denominators up to 30. The first strip is almost full, the second one is about one third "
       "full, and in the third one only narrow blocks at 0, 1/2 and 1 and thin lines remain, but the lines are "
       "spread over the whole strip.")


@figure("t8-dliu-baire", size=(FULL, 1.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.07, 1.02, -0.75, 3.75)
    for row, (n, parts) in enumerate(PARTS.items()):
        y = 2.7 - 1.25 * row
        for lo, hi in parts:
            m, w = (lo + hi) / 2, max(hi - lo, 0.0006)
            c.path([(m - w / 2, y), (m + w / 2, y), (m + w / 2, y + 0.9), (m - w / 2, y + 0.9)], closed=True,
                   color=None, width=0.0, fill="series1")
        c.path([(0, y), (1, y), (1, y + 0.9), (0, y + 0.9)], closed=True, color="muted", width=0.4)
        c.label((-0.012, y + 0.45), f"U_{n}", pos="left", size="small")
    for x, t in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
        c.label((x, 0.14), t, pos="below", size="scriptsize")
