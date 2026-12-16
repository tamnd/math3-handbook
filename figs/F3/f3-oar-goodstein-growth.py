"""F3, Chapter 5, fig:oar-goodstein-growth. The first 40 terms of the Goodstein sequence of 4 on a log scale.

The program computes the terms with the hereditary bump, checks the first values against the text (4, 26, 41, 60, 83,
109) and checks that all 40 terms increase. It plots log10 of each term against its index.
"""

import math

from mhb.figlib import FULL, figure

def bump(n, b):
    """Write n in hereditary base b and put b + 1 in place of b."""
    out, e = 0, 0
    while n:
        n, d = divmod(n, b)
        if d:
            out += d * (b + 1) ** bump(e, b)
        e += 1
    return out


def goodstein(n, count):
    g, b, out = n, 2, []
    while len(out) < count and g > 0:
        out.append(g)
        g, b = bump(g, b) - 1, b + 1
    return out


G = goodstein(4, 40)
assert G[:6] == [4, 26, 41, 60, 83, 109]
assert len(G) == 40 and all(a < b for a, b in zip(G, G[1:]))
LOG = [math.log10(g) for g in G]
assert LOG[-1] < 4

ALT = ("A plot of the first 40 terms of the Goodstein sequence of 4, with the index from 0 to 39 across and the value "
       "on a log scale up, from 1 to 10000. The points rise at each step, fast at first and then more slowly.")


@figure("f3-oar-goodstein-growth", size=(FULL, 2.2), aspect="auto", alt=ALT)
def goodstein_growth(c):
    c.axes(0, 40, 0, 4, xlabel="k", ylabel=r"g_k", xticks=[10, 20, 30, 40], yticks=[1, 2, 3, 4],
           yticklabels=["10", "10^2", "10^3", "10^4"], grid=True)
    c.polyline(list(zip(range(40), LOG)), color="muted")
    for k, y in enumerate(LOG):
        c.point((k, y), r=1.3, color="accent")
