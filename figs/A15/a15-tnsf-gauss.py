"""A15, Chapter 4, fig:tnsf-gauss. The units modulo 7 in the pairs {s, -s} and the multiplication by 3."""

from mhb.figlib import WIDE, figure, tint

S = [1, 2, 3]
MOVE = {s: 3 * s % 7 for s in S}
assert MOVE == {1: 3, 2: 6, 3: 2} and [s for s in S if MOVE[s] not in S] == [2]
ALT = ("Three boxes in a row, each with an upper and a lower number: 1 and 6, 2 and 5, 3 and 4. The upper numbers stand in filled "
       "circles. An arrow goes from 1 over the top to 3, a second arrow from 3 to 2. A dashed arrow goes from 2 down to 6, the lower number of the first box.")


@figure("a15-tnsf-gauss", size=(WIDE, 2.2), alt=ALT)
def gauss(c):
    dx, up = 2.9, 1.5
    pos = {s: (i * dx, up) for i, s in enumerate(S)} | {7 - s: (i * dx, 0) for i, s in enumerate(S)}
    for i in range(3):
        c.rounded_rect(i * dx - 0.6, -0.55, i * dx + 0.6, up + 0.55, 0.2, color="muted", width=0.8)
    curve = [(t * 2 * dx, up + 0.4 + 4 * 0.75 * t * (1 - t)) for t in (k / 40 for k in range(41))]
    assert MOVE[1] == 3
    c.path(curve, width=1.0, arrow="->")
    c.arrow((pos[3][0] - 0.38, up), (pos[2][0] + 0.38, up), width=1.0)
    c.arrow((pos[2][0] - 0.3, up - 0.24), (pos[6][0] + 0.32, 0.22), color="accent", width=1.5, dash="dashed")
    for n, p in pos.items():
        c.circle(p, 0.34, color="ink" if n in S else "muted", width=0.9, fill=tint("accent", 0.65) if n in S else "white")
        c.label(p, str(n), pos="center", size="small")
    c.label((dx, up + 1.22), r"3 \cdot 1 = 3", pos="above", size="scriptsize")
    c.label((1.5 * dx, up + 0.03), r"3 \cdot 3 = 2", pos="above", size="scriptsize")
    c.label((0.36 * dx, 0.5), r"3 \cdot 2 = -1", pos="below right", size="scriptsize")
