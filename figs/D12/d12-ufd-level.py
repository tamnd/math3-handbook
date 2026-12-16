"""D12, Chapter 5, fig:ufd-level. The level and the iteration of a node of rank 2 whose parent has rank 20.

The program computes A_k by its definition, A_0(j) = j + 1 and A_k(j) = A_{k-1}^{(j+1)}(j). It finds the level, the
largest k with A_k(2) <= 20, and the iteration, the largest i with A_level^{(i)}(2) <= 20. It checks the numbers of
the caption: A_0(2) = 3, A_1(2) = 5, A_2(2) = 23, the iterates 5, 11, 23 of A_1, the level 1, the iteration 2, and
the potential (alpha - level) rank - iter = 4 for alpha = 4.
"""

import math

from mhb.figlib import FULL, figure, style


def ack(k, j):
    if k == 0:
        return j + 1
    x = j
    for _ in range(j + 1):
        x = ack(k - 1, x)
    return x


RANK, PARENT, ALPHA = 2, 20, 4
assert [ack(k, RANK) for k in range(3)] == [3, 5, 23]
LEVEL = max(k for k in range(3) if ack(k, RANK) <= PARENT)
STEPS = [RANK]
for _ in range(3):
    STEPS.append(ack(LEVEL, STEPS[-1]))
ITER = max(i for i in range(1, 4) if STEPS[i] <= PARENT)
PHI = (ALPHA - LEVEL) * RANK - ITER
assert LEVEL == 1 and STEPS == [2, 5, 11, 23] and ITER == 2 and PHI == 4

ALT = ("A line of ranks from 0 to 24 with a dot for x at 2 and a dot for its parent at 20. Above the line, three arcs "
       "jump with the steps of A_1 from 2 to 5, from 5 to 11, and from 11 to 23; the first two stay left of 20, the "
       "third passes it and is dashed. Below the line, an arc from 2 to 3 marks A_0(2) = 3, and a dashed arc from 2 "
       "to 23 marks A_2(2) = 23, past the parent.")


def hop(c, a, b, h, color, dash="solid"):
    pts = [(a + (b - a) * t / 40, h * math.sin(math.pi * t / 40)) for t in range(41)]
    c.path(pts, color=color, width=style.VECTOR, dash=dash, arrow="->")


@figure("d12-ufd-level", size=(FULL, 1.7), alt=ALT, aspect="auto")
def level(c):
    c.number_line(0, 24, step=1, every=5, arrows="->", over=0.6)
    for i in range(3):
        a, b = STEPS[i], STEPS[i + 1]
        hop(c, a, b, 0.55 + 0.25 * i, "accent", "solid" if b <= PARENT else "dashed")
        c.label(((a + b) / 2, 0.55 + 0.25 * i), rf"A_1^{{({i + 1})}}(2) = {b}", pos="above", size="footnotesize",
                color="accent")
    hop(c, RANK, 3, -0.45, "muted")
    c.label((2.5, -0.45), "A_0(2) = 3", pos="below", size="footnotesize", color="muted")
    hop(c, RANK, 23, -1.0, "muted", "dashed")
    c.label((12.5, -1.0), "A_2(2) = 23", pos="below", size="footnotesize", color="muted")
    c.point((RANK, 0), r=2.2)
    c.point((PARENT, 0), r=2.2)
    c.label((RANK, 0), r"\mathrm{rank}(x)", pos=150, size="footnotesize")
    c.label((PARENT, 0), r"\mathrm{rank}(p(x))", pos=140, size="footnotesize")
    c.segment((PARENT, -1.2), (PARENT, 1.4), color="muted", width=style.CTRL, dash="dotted")
