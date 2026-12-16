"""F3, Chapter 5, fig:oar-opening. The Goodstein sequence of 4: its first values and the falling ordinals.

Left: the first 12 terms on a log scale. Right: the first 6 terms with their ordinals, read from the hereditary
notation with omega in place of the base. The program computes both, checks them against the text and checks that
the ordinals (as lists of base-omega digits) decrease.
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


def digits(n, b):
    """The base-b digits of n, highest first, padded to length 3 (enough for these terms)."""
    out = []
    for _ in range(3):
        n, d = divmod(n, b)
        out.append(d)
    assert n == 0 or (n == 1 and out == [0, 0, 0])
    return out[::-1]


G = goodstein(4, 12)
assert G == [4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348]
ORD = [r"\omega^\omega", r"\omega^2 \cdot 2 + \omega \cdot 2 + 2", r"\omega^2 \cdot 2 + \omega \cdot 2 + 1",
       r"\omega^2 \cdot 2 + \omega \cdot 2", r"\omega^2 \cdot 2 + \omega + 5", r"\omega^2 \cdot 2 + \omega + 4"]
DIG = [digits(g, k + 2) for k, g in enumerate(G[1:6], start=1)]
assert DIG == [[2, 2, 2], [2, 2, 1], [2, 2, 0], [2, 1, 5], [2, 1, 4]]
assert all(a > b for a, b in zip(DIG, DIG[1:]))

ALT = ("Two panels. On the left, the first 12 terms of the Goodstein sequence of 4, from 4 up to 348, on a log scale; "
       "they rise at each step. On the right, the first six terms, 4, 26, 41, 60, 83 and 109, each with its ordinal: "
       "omega to the omega, then omega squared times 2 plus omega times 2 plus 2, then plus 1, then plus 0, then "
       "omega squared times 2 plus omega plus 5, then plus 4. The ordinals fall at each step.")


@figure("f3-oar-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.0, 1.1), alt=ALT)
def opening(a, b):
    a.axes(0, 12, 0, 3, xlabel="k", ylabel=r"g_k", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3],
           yticklabels=["10", "10^2", "10^3"], grid=True)
    pts = [(k, math.log10(g)) for k, g in enumerate(G)]
    a.polyline(pts, color="muted")
    for p in pts:
        a.point(p, r=1.4, color="accent")
    for k in range(6):
        y = 5 - k
        b.label((0, y), rf"g_{k} = {G[k]}", pos="right")
        b.label((2.3, y), ORD[k], pos="right", color="accent")
        if k < 5:
            b.label((2.0, y - 0.5), ">", pos="center", color="muted")
    b.point((6.5, -0.4), r=0.1, color="light")
    b.point((0, 5.4), r=0.1, color="light")
