"""S22, Chapter 8, fig:sdi-poll (05-sdi-clt.md).

A poll of n = 1000 voters from a population with p = 0.5. The exact binomial chances of the sample proportion
k / 1000 for k from 450 to 550, as bars of the width 0.001 with the area equal to the chance, and the normal curve
with the centre 0.5 and the SD sqrt(0.25/1000), about 0.0158. The area to the right of 0.52 is shaded: exactly
0.1087, and 0.1030 by the normal curve.
"""
import math
from fractions import Fraction

from mhb.figlib import FULL, figure
from s22_infer_draw import Phi, bars, binom, npdf

N, P = 1000, Fraction(1, 2)
SE = math.sqrt(0.25 / N)
TAIL = float(sum(binom(N, P, k) for k in range(520, N + 1)))
assert round(TAIL, 4) == 0.1087 and round(1 - Phi(0.02 / SE), 4) == 0.1030


@figure("s22-sdi-poll", size=(FULL, 2.0), aspect="auto", alt="Thin bars of the binomial chances of the sample proportion for a poll of 1000 voters with p = 0.5, from 0.45 to 0.55, in the shape of a bell. A normal curve centred at 0.5 runs along the tops of the bars. The bars at 0.52 and above are shaded darker.")
def poll(c):
    c.axes(0.45, 0.55, 0, 27, xticks=[0.45, 0.47, 0.49, 0.5, 0.51, 0.53, 0.55], yticks=(), xlabel=r"\hat{p}",
           ylabel="", origin=(0.45, 0), zero="", over=0.004)
    pts = [(k / N, float(binom(N, P, k)) * N) for k in range(450, 551)]
    bars(c, [q for q in pts if q[0] < 0.52], 1 / N, k=0.85, edge=None)
    bars(c, [q for q in pts if q[0] >= 0.52], 1 / N, k=0.45, edge=None)
    c.function(lambda x: npdf(x, 0.5, SE), 0.45, 0.55, n=300, color="ink", width=0.9)
    c.segment((0.52, 0), (0.52, 21), color="muted", dash="dashed")
    c.label((0.52, 21), r"0.52", pos="above", size="footnotesize")
