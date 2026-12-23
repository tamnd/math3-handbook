"""N16, Chapter 8, fig:kse-tiling. The blocks of length q = 5 in the times 0, ..., 22, for each start i.

The program asserts that each row leaves at most 2q times uncovered, and that each time p <= n - q is the start of
exactly one block.
"""

from mhb.figlib import FULL, figure

N, Q = 23, 5
ROWS = [[s for s in range(i, N, Q) if s + Q <= N] for i in range(Q)]
FREE = [[t for t in range(N) if not any(s <= t < s + Q for s in r)] for r in ROWS]
assert sorted(s for r in ROWS for s in r) == list(range(N - Q + 1))
assert all(len(f) <= 2 * Q and len(f) + Q * len(r) == N for f, r in zip(FREE, ROWS))

ALT = ("Five rows of 23 dots, for the starts i = 0 to 4. In each row boxes hold five dots each, and the first box "
       "starts at the dot i. The dots before the first box and after the last box are single.")


@figure("n16-kse-tiling", size=(FULL * 0.85, 1.75), aspect="auto", alt=ALT)
def tiling(c):
    for i, (starts, free) in enumerate(zip(ROWS, FREE)):
        y = -i
        for k, s in enumerate(starts):
            c.region([(s - 0.36, y - 0.3), (s + Q - 0.64, y - 0.3), (s + Q - 0.64, y + 0.3), (s - 0.36, y + 0.3)],
                     color="accent", k=0.2 if k % 2 else 0.4, edge="accent", width=0.5)
        for t in range(N):
            c.point((t, y), color="ink" if t not in free else "muted", hollow=t in free, r=1.5)
        c.label((-0.7, y), f"i = {i}", pos="left", size="footnotesize")
    for t in (0, 5, 10, 15, 18, 22):
        c.label((t, -4.4), str(t), pos="below", size="footnotesize")
