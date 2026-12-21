"""D4, Chapter 8, fig:corr-graph-events. Connectivity and a triangle in G(6, p), against the product.

C is the event that G(6, p) is connected and T the event that it holds a triangle; both are increasing. The method:
the program runs through the 2^15 = 32768 graphs on 6 labeled vertices, and for each number m of edges counts the
graphs that are connected, that hold a triangle, and both. Then P(A) = sum over m of a_m p^m (1 - p)^(15 - m). The
program checks that there are 1296 = 6^4 connected graphs with 5 edges (the spanning trees), that
P(C & T) >= P(C)P(T) at the 1001 points p = k/1000, that the largest gap on these points is between 0.072 and 0.073
at p = 0.359, and the values at p = 1/2: P(C) = 1669/2048, P(T) = 26979/32768 and P(C & T) = 23133/32768.
The solid curve is P(C & T), the dashed curve the product P(C)P(T), and the two thin curves are P(C) and P(T).
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 6
PAIRS = list(itertools.combinations(range(N), 2))
E = len(PAIRS)
INDEX = {p: i for i, p in enumerate(PAIRS)}
TRIANGLES = [(INDEX[(i, j)], INDEX[(i, k)], INDEX[(j, k)]) for i, j, k in itertools.combinations(range(N), 3)]


def connected(m):
    adj = [0] * N
    for i, (a, b) in enumerate(PAIRS):
        if m >> i & 1:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
    seen, stack = 1, [0]
    while stack:
        v = stack.pop()
        new = adj[v] & ~seen
        seen |= new
        stack.extend(w for w in range(N) if new >> w & 1)
    return seen == (1 << N) - 1


COUNT = {"C": [0] * (E + 1), "T": [0] * (E + 1), "CT": [0] * (E + 1)}
for m in range(1 << E):
    e = bin(m).count("1")
    c = connected(m)
    t = any(m >> a & 1 and m >> b & 1 and m >> d & 1 for a, b, d in TRIANGLES)
    COUNT["C"][e] += c
    COUNT["T"][e] += t
    COUNT["CT"][e] += c and t
assert COUNT["C"][5] == 6 ** 4 and sum(COUNT["C"][:5]) == 0


def prob(key, p):
    return sum(a * p ** m * (1 - p) ** (E - m) for m, a in enumerate(COUNT[key]))


GRID = [k / 1000 for k in range(1001)]
GAP = [prob("CT", p) - prob("C", p) * prob("T", p) for p in GRID]
assert min(GAP) >= -1e-15
BEST = max(range(1001), key=lambda k: GAP[k])
assert GRID[BEST] == 0.359 and 0.072 < GAP[BEST] < 0.073
H = Fraction(1, 2)
assert (prob("C", H), prob("T", H), prob("CT", H)) == (Fraction(1669, 2048), Fraction(26979, 32768),
                                                       Fraction(23133, 32768))

ALT = ("A plot over p from 0 to 1 of four rising curves from 0 to 1. Two thin curves are the probabilities that "
       "G(6, p) is connected and that it holds a triangle. A solid curve, the probability of both, lies above a "
       "dashed curve, the product of the two probabilities. The gap between them is largest, about 0.07, near "
       "p = 0.36, and closes at both ends.")


@figure("d4-corr-graph-events", size=(FULL, 2.4), aspect="auto", alt=ALT)
def graph_events(c):
    c.axes(0, 1, 0, 1, xlabel="p", ylabel="", xticks=[0, 0.5, 1], yticks=[0.5, 1], xticklabels=["0", "1/2", "1"])
    pts = GRID[::10]
    c.curve([(p, prob("C", p)) for p in pts], color="muted", width=style.CTRL)
    c.curve([(p, prob("T", p)) for p in pts], color="muted", width=style.CTRL, dash="dotted")
    c.curve([(p, prob("CT", p)) for p in pts], color="series1")
    c.curve([(p, prob("C", p) * prob("T", p)) for p in pts], color="series2", dash="dashed")
    p = GRID[BEST]
    c.segment((p, prob("C", p) * prob("T", p)), (p, prob("CT", p)), color="ink", width=style.CTRL)
    key = [("muted", style.CTRL, None, r"\mathbb{P}(C)"), ("muted", style.CTRL, "dotted", r"\mathbb{P}(T)"),
           ("series1", None, None, "both"), ("series2", None, "dashed", "product")]
    for i, (color, width, dash, name) in enumerate(key):
        y = 0.62 - 0.15 * i
        opts = {"color": color}
        if width is not None:
            opts["width"] = width
        if dash is not None:
            opts["dash"] = dash
        c.curve([(0.72, y), (0.8, y)], **opts)
        if name.startswith("\\"):
            c.label((0.82, y), name, pos="right", size="scriptsize", color=color)
        else:
            c.text((0.82, y), name, pos="right", size="footnotesize", color=color)
