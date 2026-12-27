"""F8, Chapter 1, fig:mstr-skolem. The sets X_0, X_1, X_2 of the downward theorem inside N and M.

The program checks the nesting of the frames and that each arrow goes from one set into the next one, and not into a
smaller set. It also closes a finite set under two sample functions to see the levels grow one after the other.
"""

from mhb.figlib import FULL, figure, tint

FRAMES = {"X_0": (0.6, 0.55, 2.0, 1.5), "X_1": (0.45, 0.4, 3.7, 1.95), "X_2": (0.3, 0.25, 5.4, 2.4),
          "N": (0.15, 0.1, 7.6, 2.85), "M": (0, -0.05, 9.0, 3.3)}
ORDER = list(FRAMES)
P = [(1.3, 0.85), (3.0, 0.85), (4.65, 0.85), (6.3, 0.85)]


def inside(p, box):
    return box[0] < p[0] < box[2] and box[1] < p[1] < box[3]


for small, big in zip(ORDER, ORDER[1:]):
    s, b = FRAMES[small], FRAMES[big]
    assert inside(s[:2], b) and inside(s[2:], b)
for k, p in enumerate(P):
    assert inside(p, FRAMES[ORDER[k]]) and (k == 0 or not inside(p, FRAMES[ORDER[k - 1]]))

level = {0}                          # a sample: the closure of {0} under x -> 2x + 1 and x -> x + 3
for _ in range(4):
    nxt = level | {2 * x + 1 for x in level} | {x + 3 for x in level}
    assert level < nxt
    level = nxt

ALT = ("Five frames inside each other, labelled from the inside to the outside X_0, X_1, X_2, N and M. The frame of N "
       "is colored. An arrow goes from a point in X_0 to a point in X_1 outside X_0, a second arrow goes on to a point "
       "in X_2 outside X_1, and a third arrow leads to three dots in N outside X_2.")


@figure("f8-mstr-skolem", size=(FULL * 0.95, 2.0), alt=ALT)
def skolem(c):
    shade = {"M": 0.985, "N": 0.95, "X_2": 0.9, "X_1": 0.84, "X_0": 0.76}
    for name in reversed(ORDER):
        x0, y0, x1, y1 = FRAMES[name]
        c.rounded_rect(x0, y0, x1, y1, 0.13, color="accent" if name == "N" else "ink",
                       width=1.0 if name == "N" else 0.7, fill=tint("accent", shade[name]))
        c.label((x1, y1), name, pos="below left", size="footnotesize", gap=3, color="accent" if name == "N" else "ink")
    c.point(P[0], r=2.2)
    c.label(P[0], "a", pos="above", size="footnotesize", gap=3)
    for k in (1, 2):
        c.point(P[k], r=2.2, color="accent")
    for k in range(3):
        c.arrow((P[k][0] + 0.12, P[k][1]), (P[k + 1][0] - (0.12 if k < 2 else 0.3), P[k + 1][1]), color="accent",
                width=0.8)
    c.label(P[1], r"b = f_\varphi(a)", pos="above", size="scriptsize", gap=4)
    c.label(P[2], r"f_\psi(a, b)", pos="above", size="scriptsize", gap=4)
    c.label(P[3], r"\cdots", pos="center", size="footnotesize")
