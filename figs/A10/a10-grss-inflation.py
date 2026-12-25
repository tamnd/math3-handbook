"""A10, Chapter 10, fig:grss-inflation. Inflation, restriction and the transgression for n = 2 with an empty row q = 1."""

from mhb.figlib import FULL, figure

ROWS = (0, 2)
OUT = [(r, 2 - r + 1, r) for r in range(2, 6) if 2 - r + 1 in ROWS]
assert OUT == [(3, 0, 3)]  # the one differential that leaves (0, 2) and ends in a row that is not 0
assert [(p, 2 - p) for p in range(3) if 2 - p in ROWS] == [(0, 2), (2, 0)]

ALT = ("A grid of places with p from 0 to 3 and q from 0 to 2. The row q equal to 1 has the entry 0 everywhere. The place "
       "(0, 2) has H 2 of N with values in A, with the invariants of Q. The places (2, 0) and (3, 0) have H 2 and H 3 of Q "
       "with values in the invariants of N on A. Below the grid stands H 2 of G with values in A. An arrow with the name "
       "inf goes from (2, 0) to it, and an arrow with the name res goes from it to (0, 2). A colored arrow with the name "
       "d 3 goes from (0, 2) to (3, 0).")
S, T = 2.7, 1.15


def between(a, b, u, v):
    return tuple(x + u * (y - x) for x, y in zip(a, b)), tuple(x + v * (y - x) for x, y in zip(a, b))


@figure("a10-grss-inflation", size=(FULL, 2.6), alt=ALT)
def inflation(c):
    NAMES = {(0, 2): "H^2(N, A)^Q", (2, 0): "H^2(Q, A^N)", (3, 0): "H^3(Q, A^N)"}
    for p in range(4):
        for q in range(3):
            if q == 1:
                c.label((S * p, T), "0", pos="center", color="muted", size="footnotesize")
            elif (p, q) in NAMES:
                c.label((S * p, T * q), NAMES[p, q], pos="center", size="small")
            else:
                c.point((S * p, T * q), r=1.6, color="muted")
    G = (S * 1.0, -1.35)
    c.label(G, "H^2(G, A)", pos="center", size="small")
    a, b = between((S * 2, 0), G, 0.22, 0.72)
    c.arrow(a, b, width=1.0)
    c.label((S * 1.62, -0.85), r"\operatorname{inf}", pos="center", size="footnotesize")
    a, b = between(G, (0, 2 * T), 0.1, 0.9)
    c.arrow(a, b, width=1.0)
    c.label((S * 0.47, -0.45), r"\operatorname{res}", pos="left", size="footnotesize")
    a, b = between((0, 2 * T), (S * 3, 0), 0.14, 0.86)
    c.arrow(a, b, color="accent", width=1.3)
    c.label((S * 1.62, 1.35 * T), "d_3", pos="center", color="accent", size="small")
    for q in range(3):
        c.label((-1.55, T * q), str(q), pos="center", size="footnotesize")
    for p in range(4):
        c.label((S * p, 2 * T + 0.65), str(p), pos="center", size="footnotesize")
    c.label((S * 3 + 0.7, 2 * T + 0.65), "p", pos="center")
    c.label((-1.55, 2 * T + 0.65), "q", pos="center")
