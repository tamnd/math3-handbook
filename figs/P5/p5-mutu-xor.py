"""P5, Chapter 2, fig:mutu-xor. A condition can create information and can destroy it.

Panel 1 is for independent fair bits X, Y and Z = X + Y modulo 2, panel 2 for three equal fair bits. The program
computes I(X; Y) and I(X; Y | Z) from the joint laws.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, tint


def info(q):
    """I(X; Y) for a joint law as a dictionary."""
    px, py = {}, {}
    for (x, y), w in q.items():
        px[x], py[y] = px.get(x, 0) + w, py.get(y, 0) + w
    return sum(w * np.log2(w / (px[x] * py[y])) for (x, y), w in q.items() if w > 0)


def both(law):
    pair, total = {}, 0.0
    for (x, y, _), w in law.items():
        pair[x, y] = pair.get((x, y), 0) + w
    for z in (0, 1):
        pz = sum(w for t, w in law.items() if t[2] == z)
        total += pz * info({t[:2]: w / pz for t, w in law.items() if t[2] == z})
    return float(info(pair)), float(total)


SUM = both({(x, y, (x + y) % 2): 0.25 for x, y in itertools.product((0, 1), repeat=2)})
EQUAL = both({(x, x, x): 0.5 for x in (0, 1)})
assert np.allclose(SUM, (0, 1)) and np.allclose(EQUAL, (1, 0))

ALT = ("Two panels, each with a place for I(X; Y) and a place for I(X; Y | Z). Left: the first place has the "
       "height 0 and the second a bar of height 1. Right: the first place has a bar of height 1 and the second "
       "the height 0.")


@figure("p5-mutu-xor", size=(FULL, 1.75), panels=2, aspect="auto", alt=ALT)
def xor(a, b):
    for c, values in ((a, SUM), (b, EQUAL)):
        for k, v in enumerate(values):
            x = 1 + 2 * k
            if v > 0.5:
                c.polygon([(x - 0.45, 0), (x + 0.45, 0), (x + 0.45, v), (x - 0.45, v)], fill=tint("accent", 0.6),
                          color="accent", width=0.8)
            else:
                c.segment((x - 0.45, 0), (x + 0.45, 0), color="accent", width=2.2)
            c.label((x, round(v)), str(round(v)), pos="above", size="footnotesize", gap=3)
        c.axes(0, 4, 0, 1.2, xlabel="", ylabel="", xticks=[1, 3], xticklabels=["I(X; Y)", "I(X; Y \\mid Z)"],
               yticks=[1], over=0.05)
    a.caption = "$Z = X + Y$ modulo $2$"
    b.caption = "$X = Y = Z$"
