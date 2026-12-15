"""P1, Chapter 3, fig:rv-density-area. A probability as an area under a density, and as a rise of F.

The waiting time with density f(t) = e^{-t} for t >= 0. (a) The shaded area over [0.5, 1.5] is
P(0.5 < T <= 1.5) = e^{-0.5} - e^{-1.5} = 0.383. (b) The same number is F(1.5) - F(0.5) for F(t) = 1 - e^{-t}. The
program checks the area by a Riemann sum against the difference of F.
"""

import math

from mhb.figlib import FULL, figure, tint

A, B = 0.5, 1.5
N = 20000
RIEMANN = sum(math.exp(-(A + (k + 0.5) * (B - A) / N)) for k in range(N)) * (B - A) / N
EXACT = math.exp(-A) - math.exp(-B)
assert abs(RIEMANN - EXACT) < 1e-8 and abs(EXACT - 0.383) < 5e-4

ALT = ("Two panels. On the left the graph of e^(-t), falling from 1 at t = 0; the region under it between t = 0.5 "
       "and t = 1.5 is shaded and labelled 0.383. On the right the graph of 1 - e^(-t); dashed lines mark its values "
       "at 0.5 and 1.5, and a brace between them is labelled 0.383.")

H = 1.6


@figure("p1-density-area", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def area(a, b):
    a.axes(-0.3, 3.6, 0, H, xlabel="t", ylabel="f(t)", xticks=[0.5, 1, 1.5, 2, 3], yticks=[H], yticklabels=["1"],
           xticklabels=["", "1", "", "2", "3"], origin=(0, 0))
    xs = [A + k * (B - A) / 60 for k in range(61)]
    a.region([(A, 0)] + [(x, H * math.exp(-x)) for x in xs] + [(B, 0)], color="accent", k=0.6)
    a.function(lambda t: H * math.exp(-t), 0, 3.6, color="accent")
    a.label((A, 0), "a", pos="below", size="footnotesize")
    a.label((B, 0), "b", pos="below", size="footnotesize")
    a.label((1.0, 0.22), "0.383", pos="center", size="footnotesize")
    a.caption = "area under the density"
    b.axes(-0.3, 3.6, 0, H, xlabel="t", ylabel="F(t)", xticks=[0.5, 1, 1.5, 2, 3], yticks=[H], yticklabels=["1"],
           xticklabels=["a", "1", "b", "2", "3"], origin=(0, 0))
    b.function(lambda t: H * (1 - math.exp(-t)), 0, 3.6, color="accent")
    fa, fb = H * (1 - math.exp(-A)), H * (1 - math.exp(-B))
    b.helper((A, 0), (A, fa))
    b.helper((B, 0), (B, fb))
    b.helper((A, fa), (2.6, fa))
    b.helper((B, fb), (2.6, fb))
    b.brace((2.6, fb), (2.6, fa), "0.383", size="footnotesize")
    b.caption = r"rise of $F$ from $a$ to $b$"
