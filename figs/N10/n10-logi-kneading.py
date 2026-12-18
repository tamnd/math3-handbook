"""N10, Chapter 7, fig:logi-kneading. The kneading sequence of the logistic map against mu.

Row k of the picture, counted from the top, shows the k-th symbol of the itinerary of the critical point 1/2, that
is, whether f^k(1/2) lies right of 1/2 (R, in the accent) or left of it (L, light), for 2.9 <= mu <= 4 in 440
columns. The first symbol is R for every mu > 2. The superstable parameters s_1, s_2 and s_3 of the cascade and the
superstable parameter s^(3) of period 3 are marked: there 1/2 returns to itself, and the symbols change as mu
crosses. The program checks the first symbols on both sides of s_1, s_2 and s^(3) (RRRR and RLRL at s_1, RLRL and
RLRR at s_2, RLRRLR and RLLRLL at s^(3)), and that row k, counted from 0, has at most 2^(k+1) runs of one colour.
"""

from logikit import newton, superstable

from mhb.figlib import FULL, figure, tint

M0, M1, NX, K = 2.9, 4.0, 440, 12
S = superstable(3)
P3 = newton(3.83, 3)


def word(mu, k=K):
    x, out = 0.5, []
    for _ in range(k):
        x = mu * x * (1 - x)
        out.append("R" if x > 0.5 else "L")
    return "".join(out)


assert word(S[1] - 1e-9, 4) == "RRRR" and word(S[1] + 1e-9, 4) == "RLRL"
assert word(S[2] - 1e-9, 4) == "RLRL" and word(S[2] + 1e-9, 4) == "RLRR"
assert word(P3 - 1e-9, 6) == "RLRRLR" and word(P3 + 1e-9, 6) == "RLLRLL"
COLS = [word(M0 + (M1 - M0) * (i + 0.5) / NX) for i in range(NX)]
RUNS = []
for k in range(K):
    i0 = 0
    for i in range(1, NX + 1):
        if i == NX or COLS[i][k] != COLS[i0][k]:
            RUNS.append((k, i0, i, COLS[i0][k]))
            i0 = i
for k in range(K):
    assert sum(1 for r in RUNS if r[0] == k) <= 2 ** (k + 1)
assert all(c[0] == "R" for c in COLS)
SX = 3.6      # the canvas stretches mu by SX
DY = 0.11     # the height of a row

ALT = ("A strip picture: twelve rows of colour against mu from 2.9 to 4. The top row is all dark (R); the second "
       "is dark up to s1 and light after. Lower rows change between dark and light more and more often towards the right, and the "
       "pattern of changes repeats on smaller and smaller scales towards the limit of the cascade. Ticks mark the "
       "superstable parameters of periods 2, 4 and 8 and of period 3.")


@figure("n10-logi-kneading", size=(FULL, 2.0), aspect="auto", alt=ALT)
def kneading(c):
    dx = (M1 - M0) / NX
    c.view(SX * M0 - 0.45, SX * M1 + 0.2, -K * DY - 0.32, 0.12)
    for k, i0, i1, s in RUNS:
        x0, x1 = SX * (M0 + i0 * dx), SX * (M0 + i1 * dx)
        y0, y1 = -(k + 1) * DY, -k * DY
        col = tint("accent", 0.0) if s == "R" else tint("accent", 0.85)
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, fill=col)
    for k in (1, 6, 12):
        c.label((SX * M0, -(k - 0.5) * DY), str(k), pos="left", gap=3, size="small")
    c.label((SX * M0 - 0.3, -K * DY / 2), "k", pos="center")
    for mu, lab in [(S[1], "s_1"), (S[2], "s_2"), (S[3], "s_3"), (P3, "s^{(3)}"), (M1, "4")]:
        c.tick((SX * mu, -K * DY), (0, 1), length=4)
        c.label((SX * mu, -K * DY), lab, pos="below", gap=3, size="small")
    c.label((SX * M1 + 0.08, -K * DY), r"\mu", pos="right", gap=2)
