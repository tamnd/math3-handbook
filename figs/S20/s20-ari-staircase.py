"""S20, Chapter 2, fig:ari-staircase (02-ari-nth-term.md).

The terms 3, 5, 7, 9, 11, 13 of the arithmetic sequence with a_1 = 3 and d = 2, as bars. Each bar is the first
term (light) with n - 1 blocks of height d on top (darker). The brace on the last bar marks the 5 steps of d.
"""
from mhb.figlib import FULL, figure

a1, d, N, W = 3, 2, 6, 0.62
terms = [a1 + (n - 1) * d for n in range(1, N + 1)]
assert terms == [3, 5, 7, 9, 11, 13]
S = 0.22   # one unit of height


@figure("s20-ari-staircase", size=(FULL * 0.75, 2.1), aspect="auto", alt="Six bars for the terms 3, 5, 7, 9, 11 and 13. Each bar has a light block of height 3, the first term, and above it 0, 1, 2, 3, 4 or 5 darker blocks of height 2, the common difference. A brace beside the last bar marks its 5 blocks.")
def staircase(c):
    c.segment((0.3, 0), (N + 0.7, 0), color="ink")
    for n in range(1, N + 1):
        x0, x1 = n - W / 2, n + W / 2
        c.region([(x0, 0), (x1, 0), (x1, a1 * S), (x0, a1 * S)], color="accent", k=0.85, edge="ink")
        for j in range(n - 1):
            y0 = (a1 + j * d) * S
            c.region([(x0, y0), (x1, y0), (x1, y0 + d * S), (x0, y0 + d * S)], color="accent", k=0.55, edge="ink")
        c.label((n, 0), f"a_{n}", pos="below", size="footnotesize")
        c.label((n, terms[n - 1] * S), str(terms[n - 1]), pos="above", size="footnotesize")
    c.label((1, a1 * S / 2), "a_1", pos="center", size="scriptsize")
    c.label((N, (a1 + d / 2) * S), "d", pos="center", size="scriptsize", color="ink")
    c.brace((N + W / 2 + 0.08, terms[-1] * S), (N + W / 2 + 0.08, a1 * S), "5d", size="footnotesize")
