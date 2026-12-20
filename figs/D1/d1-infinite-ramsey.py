"""D1, Chapter 14, fig:infinite-ramsey. The first four steps of the proof of prop:ramsey-infinite-pairs.

Row i shows the set X_{i-1} among the first 28 natural numbers. Its least element is v_i, drawn as a ringed disk in
the color c_i. The other elements of X_{i-1} that are joined to v_i in the color c_i form X_i and are filled in that
color; the rest are hollow and grey. The dots at the right end stand for the rest of the infinite set. The method:
the coloring of the pairs is drawn from a seeded generator (seed 13), and the program runs the proof on the first
28 numbers, keeping the larger part at each step in place of an infinite part.
"""

import random

from mhb.figlib import FULL, figure

RED, BLUE = "series5", "series1"
N, STEPS, DX, DY = 28, 4, 0.33, 0.42
rng = random.Random(13)
COLOR = {(i, j): rng.choice("RB") for i in range(N) for j in range(i + 1, N)}

ROWS = []                                   # (X_{i-1}, v_i, c_i, X_i)
X = list(range(N))
for _ in range(STEPS):
    v, rest = X[0], X[1:]
    red = [w for w in rest if COLOR[(v, w)] == "R"]
    blue = [w for w in rest if COLOR[(v, w)] == "B"]
    c, nxt = ("R", red) if len(red) >= len(blue) else ("B", blue)
    ROWS.append((X, v, c, nxt))
    X = nxt
assert [r[2] for r in ROWS] == ["R", "B", "B", "R"] and [len(r[3]) for r in ROWS] == [15, 8, 4, 3]
for i, (_, v, c, _) in enumerate(ROWS):                 # v_i is joined to each later v_j in the color c_i
    for _, w, _, _ in ROWS[i + 1:]:
        assert COLOR[(v, w)] == c

ALT = ("Four rows of dots for the numbers 0 to 27, each row ending in three dots. Row 1 has all 28 numbers; 0 is "
       "ringed in red, and 15 of the others are filled red. Row 2 has those 15; the least is ringed in blue, and 8 "
       "are filled blue. Row 3 has those 8; the least is ringed in blue, and 4 are filled blue. Row 4 has those 4; "
       "the least is ringed in red, and 3 are filled red. Labels on the left name the sets X_0 to X_3, and on the "
       "right the colors c_1 to c_4.")


@figure("d1-infinite-ramsey", size=(FULL, 2.0), alt=ALT)
def infinite(c):
    for i, (xs, v, col, nxt) in enumerate(ROWS):
        y = -i * DY
        hue = RED if col == "R" else BLUE
        c.label((-0.35, y), f"X_{i}", pos="left", size="small")
        for w in xs:
            p = (w * DX, y)
            if w == v:
                c.circle(p, 0.1, color=hue, width=1.2)
                c.point(p, r=1.8, color=hue)
                c.label(p, f"v_{i + 1}", pos="below", size="scriptsize", gap=5)
            elif w in nxt:
                c.point(p, r=1.8, color=hue)
            else:
                c.point(p, r=1.5, color="muted", hollow=True)
        for k in range(3):
            c.point((N * DX + 0.1 + 0.12 * k, y), r=0.7, color="muted")
        name = "red" if col == "R" else "blue"
        c.label((N * DX + 0.5, y), rf"c_{i + 1} = \text{{{name}}}", pos="right", size="scriptsize")
