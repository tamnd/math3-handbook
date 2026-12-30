"""D15, Chapter 7, fig:dimr-lsh. Bit sampling on words of d = 16 bits with r = 2, c = 2 and n = 1000, as in
ex:dimr-bits-16: k = 25 and L = 29. For a word at the distance t from the query, one function h_i collides with
probability 1 - t/16, and the tables put the word with the query in some table with probability
1 - (1 - (1 - t/16)^25)^29.

The program checks k and L, and the values of the example: 0.6494 at t = 2, 0.0216 at t = 4 and 0.0025 at t = 5.
"""

import math

from mhb.figlib import figure, style

D, N = 16, 1000
P1, P2 = 1 - 2 / D, 1 - 4 / D
RHO = math.log(1 / P1) / math.log(1 / P2)
K = math.ceil(math.log(N) / math.log(1 / P2))
L = math.ceil(N ** RHO / P1)
assert (K, L) == (25, 29)


def one(t):
    return 1 - t / D


def tables(t):
    return 1 - (1 - one(t) ** K) ** L


assert abs(tables(2) - 0.6494) < 5e-5 and abs(tables(4) - 0.0216) < 5e-5 and abs(tables(5) - 0.0025) < 5e-5
TS = [16 * i / 320 for i in range(321)]

ALT = ("A plot of probabilities against the distance t from 0 to 16. A dashed straight line falls from 1 at "
       "distance 0 to 0 at distance 16; it is the collision probability of one function. A solid curve stays near "
       "1 for small distances, is about 0.65 at distance 2, falls steeply, and is near 0 from distance 5 on. Thin "
       "vertical lines mark the distances 2 and 4.")


@figure("d15-dimr-lsh", size=(4.55, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 16, 0, 1, xlabel="t", ylabel="", xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
           yticks=[0, 0.25, 0.5, 0.75, 1], yticklabels=["0", "0.25", "0.5", "0.75", "1"], zero="0", over=0.1)
    for t, name in ((2, "r"), (4, "cr")):
        c.segment((t, 0), (t, 1), color="light", width=style.CTRL)
        c.label((t, 1), name, pos="above", size="footnotesize", gap=1.5)
    c.curve([(t, one(t)) for t in TS], color="series2", width=style.VECTOR, dash="dashed")
    c.curve([(t, tables(t)) for t in TS], color="series1", width=style.CURVE)
