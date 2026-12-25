"""A7, Chapter 7, fig:kpit-nagata. Nagata's Noetherian ring of infinite dimension.

The variables x_1, x_2, ... of A = k[x_1, x_2, ...] split into blocks of sizes 1, 2, 3, 4, ... . The i-th block
generates the prime p_i. Above the i-th block the figure draws the chain (0), (first variable), (first two), ...,
p_i, which has length i and ends at p_i. The program builds the blocks and the chains as sets of variables and checks
that each chain is strictly increasing, has length i and ends at the whole block.
"""

from mhb.figlib import WIDE, figure

BLOCKS = []
n = 1
for i in range(1, 5):
    BLOCKS.append(list(range(n, n + i)))
    n += i
assert [len(b) for b in BLOCKS] == [1, 2, 3, 4] and BLOCKS[2] == [4, 5, 6]
CHAINS = [[set(b[:j]) for j in range(len(b) + 1)] for b in BLOCKS]
for i, ch in enumerate(CHAINS, start=1):
    assert len(ch) - 1 == i and ch[0] == set() and ch[-1] == set(BLOCKS[i - 1])
    assert all(a < b for a, b in zip(ch, ch[1:]))   # strict inclusions

ALT = ("Ten dots in a row, grouped by rounded boxes into blocks of 1, 2, 3 and 4 variables. Above each block a "
       "vertical chain of dots rises, of 2, 3, 4 and 5 dots, with the top dot labelled p_i.")

DX, GAP, DY = 0.42, 0.45, 0.42


@figure("a7-kpit-nagata", size=(WIDE * 0.85, 2.6), alt=ALT)
def nagata(c):
    x = 0.0
    for i, b in enumerate(BLOCKS, start=1):
        xs = [x + DX * j for j in range(len(b))]
        c.rounded_rect(xs[0] - 0.18, -0.2, xs[-1] + 0.18, 0.2, 0.1, color="muted", width=0.6)
        for xv, v in zip(xs, b):
            c.point((xv, 0.0), color="ink")
            c.label((xv, -0.2), f"x_{{{v}}}", pos="below", size="footnotesize")
        mid = (xs[0] + xs[-1]) / 2
        ys = [0.55 + DY * j for j in range(i + 1)]
        for y0, y1 in zip(ys, ys[1:]):
            c.segment((mid, y0), (mid, y1), color="accent", width=1.2)
        for y in ys:
            c.point((mid, y), color="accent")
        c.label((mid, ys[-1]), rf"\mathfrak{{p}}_{{{i}}}", pos="above", size="footnotesize", color="accent")
        x = xs[-1] + DX + GAP
    c.label((x - GAP * 0.5, 0.0), r"\cdots", pos="center", size="small")
