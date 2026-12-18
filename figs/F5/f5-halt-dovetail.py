"""F5, Chapter 6, fig:halt-dovetail. Dovetailing HaltsIfEven for the stages 0 to 11.

Column x is the input, row t the budget of steps, time going down. The program runs alg:halt-dovetail
(f5halt.dovetail) on HaltsIfEven of Chapter 1 and writes the stage s = x + t in each cell that it visits. It checks
that the run on 2i takes 3i + 1 steps, that 2i is listed at stage 5i + 1 (so 0, 2, 4 at the stages 1, 6, 11), and
that the odd inputs never halt.
"""

from f5halt import HALTS_IF_EVEN, dovetail, halts, steps

from mhb.figlib import FULL, figure, tint

N = 12
FOUND, CELLS = dovetail(lambda x, b: steps(HALTS_IF_EVEN, x, limit=b), N - 1)
assert FOUND == [(2 * i, 3 * i + 1, 5 * i + 1) for i in range(3)]
assert all(steps(HALTS_IF_EVEN, 2 * i) == 3 * i + 1 for i in range(20))
assert not any(halts(HALTS_IF_EVEN, 2 * i + 1) for i in range(20))
HITS = {(x, t) for x, t, _ in FOUND}

ALT = ("A grid with columns x = 0 to 11 and rows t = 0 to 11, t going down. Each visited cell holds its stage x + t, "
       "so the stages run along the diagonals. Column 0 stops at t = 1, column 2 at t = 4 and column 4 at t = 7, "
       "where filled cells mark the halts; the other columns are visited down to the diagonal x + t = 11. The odd "
       "columns are shaded.")

CW, RH = 0.38, 0.2


@figure("f5-halt-dovetail", size=(FULL * 0.9, 3.1), alt=ALT)
def dovetail_fig(c):
    c.view(-0.45, CW * N + 0.05, -RH * N - 0.08, 0.5)
    c.label((CW * N / 2, 0.38), "x", pos="center", size="footnotesize")
    c.label((-0.38, -RH * N / 2), "t", pos="center", size="footnotesize")
    for x in range(N):
        c.label((CW * (x + 0.5), 0.0), str(x), pos="above", size="scriptsize", gap=1.5)
        if x % 2 == 1:
            c.path([(CW * x, 0), (CW * (x + 1), 0), (CW * (x + 1), -RH * N), (CW * x, -RH * N)], closed=True,
                   color=None, fill=tint("muted", 0.88))
    for t in range(N):
        c.label((0.0, -RH * (t + 0.5)), str(t), pos="left", size="scriptsize", gap=1.5)
    for x, t in CELLS:
        x0, y0 = CW * x, -RH * t
        sq = [(x0, y0), (x0 + CW, y0), (x0 + CW, y0 - RH), (x0, y0 - RH)]
        hit = (x, t) in HITS
        c.path(sq, closed=True, color="accent" if hit else "light", width=0.8 if hit else 0.4,
               fill=tint("accent", 0.55) if hit else None)
        c.label((x0 + CW / 2, y0 - RH / 2), str(x + t), pos="center", size="scriptsize",
                color="ink" if hit else "muted")
