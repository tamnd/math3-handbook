"""D11, Chapter 3, fig:mono-bath-graph. The state graph of the coins of IMO 2019, Problem 5, for n = 3.

With k coins showing H, a step turns over the k-th coin from the left. The method: the program builds the arrow
from each of the 8 configurations to the next one, checks that the arrows form a tree into TTT, computes L(C) as the
number of steps to TTT, checks the example of the problem, THT -> HHT -> HTT -> TTT, and checks that the average of
L is 3 = n(n + 1)/4 and the largest value is 6 = n(n + 1)/2. The configurations are drawn in columns by L.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

N = 3


def step(c):
    k = c.count("H")
    i = k - 1
    return c[:i] + ("T" if c[i] == "H" else "H") + c[i + 1:]


def L(c):
    n = 0
    while "H" in c:
        c, n = step(c), n + 1
    return n


STATES = ["".join(p) for p in product("TH", repeat=N)]
LS = {c: L(c) for c in STATES}
assert step("THT") == "HHT" and step("HHT") == "HTT" and step("HTT") == "TTT" and LS["THT"] == 3
assert sum(LS.values()) * 4 == len(STATES) * N * (N + 1) and max(LS.values()) == N * (N + 1) // 2
assert sorted(LS.values()) == [0, 1, 2, 3, 3, 4, 5, 6]

COLUMNS = {}
for c in sorted(STATES, key=lambda s: (LS[s], s)):
    COLUMNS.setdefault(LS[c], []).append(c)
POS = {}
for l, cs in COLUMNS.items():
    for r, c in enumerate(cs):
        POS[c] = (l * 0.72, -r * 0.5)

ALT = ("Eight boxes labelled by strings of three letters H and T, in seven columns by their value of L from 0 to 6. "
       "Arrows go from each box to the next configuration: THH to TTH to HTH to HHH to HHT to HTT to TTT, and THT "
       "to HHT, so that HHH and THT share the column L = 3. Under the columns the values L = 0 to 6 are written.")
CHAIN = ["THH", "TTH", "HTH", "HHH", "HHT", "HTT", "TTT"]
assert all(step(CHAIN[k]) == CHAIN[k + 1] for k in range(6)) and step("THT") == "HHT"


@figure("d11-mono-bath-graph", size=(FULL, 1.25), alt=ALT)
def bath(c):
    for s, (x, y) in POS.items():
        c.rounded_rect(x - 0.27, y - 0.15, x + 0.27, y + 0.15, 0.05, color="ink", width=0.5,
                       fill=tint("accent", 0.85) if s == "TTT" else "white")
        c.label((x, y), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")
    for s in STATES:
        if s != "TTT":
            (x0, y0), (x1, y1) = POS[s], POS[step(s)]
            c.arrow((x0 - 0.28, y0), (x1 + 0.28, y1), color="muted", width=0.5)
    for l in COLUMNS:
        c.label((l * 0.72, -0.75), rf"L = {l}", pos="center", size="scriptsize", color="muted")
