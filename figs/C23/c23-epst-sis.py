"""C23, Chapter 5, fig:epst-sis. One run of the SIS chain with n = 100 and lambda = 1.5 from i = 33 infected
people, near the level n (1 - 1/lambda) = 33.3: up at the rate 1.5 i (100 - i)/100, down at the rate i. The run
stays near the level for a long time and then dies out.

The run comes from the fixed seed 20270104 of Python's random module. The state is drawn at the times 0, 0.5, 1,
.... The program checks that the run ends at a time between 900 and 950 and that it stays above 5 up to the time
850.
"""

import random

from mhb.figlib import FULL, figure

N, LAM = 100, 1.5
rng = random.Random(20270104)
t, i, path = 0.0, 33, [(0.0, 33)]
while i > 0:
    up = LAM * i * (N - i) / N
    t += rng.expovariate(up + i)
    i += 1 if rng.random() * (up + i) < up else -1
    path.append((t, i))
END = t
assert 900 < END < 950
GRID, j, SAMPLE = [k * 0.5 for k in range(int(END / 0.5) + 1)], 0, []
for s in GRID:
    while j + 1 < len(path) and path[j + 1][0] <= s:
        j += 1
    SAMPLE.append((s, path[j][1]))
SAMPLE.append((END, 0))
assert min(y for s, y in SAMPLE if s <= 850) > 5

ALT = ("Time from 0 to 1000 across, number infected from 0 to 70 up. The path moves up and down around the dashed "
       "level 33.3, mostly between 15 and 50, for more than 850 time units. Near t = 900 it falls to 0 and stays "
       "there.")


@figure("c23-epst-sis", size=(0.8 * FULL, 2.2), aspect="auto", alt=ALT)
def sis(c):
    c.axes(0, 1040, 0, 70, xlabel="t", ylabel="i", xticks=[250, 500, 750, 1000], yticks=[20, 40, 60], over=4)
    c.segment((0, N * (1 - 1 / LAM)), (1000, N * (1 - 1 / LAM)), color="muted", dash="dashed")
    c.polyline(SAMPLE, color="accent", width=0.5)
    c.label((END, 0), "\\tau_n", pos="above right", size="footnotesize")
