"""F14, Chapter 4, fig:hpfm-ordinals. The map f: 5 → 4 with the sizes (2, 0, 3, 0) in three forms.

The program finds the surjection and the injection from f, and checks that the string diagram gives f back.
"""

from mhb.figlib import FULL, figure

from _hopf14 import dot, mul, ring
from _strings14 import down, strand

SIZES = (2, 0, 3, 0)
f = [j for j, k in enumerate(SIZES, 1) for _ in range(k)]
VALUES = sorted(set(f))
onto = [VALUES.index(v) + 1 for v in f]
into = VALUES
assert f == [1, 1, 3, 3, 3] and onto == [1, 1, 2, 2, 2] and into == [1, 3]
assert [into[i - 1] for i in onto] == f

# the string diagram as layers on words: products first, then units
word = [[i] for i in range(1, 6)]
word[0:2] = [word[0] + word[1]]
word[1:3] = [word[1] + word[2]]
word[1:3] = [word[1] + word[2]]
word.insert(1, [])
word.insert(3, [])
assert [len(w) for w in word] == list(SIZES) and sum(word, []) == [1, 2, 3, 4, 5]

ALT = ("Three pictures of one map from five points above to four points below. Left: arrows from 1 and 2 to 1, and from "
       "3, 4 and 5 to 3; the points 2 and 4 below get no arrow. Middle: the same map in two steps, first onto two points, "
       "then from these to the points 1 and 3 of four. Right: five strands from above. The strands 1 and 2 meet and end "
       "below at 1. The strands 3, 4 and 5 meet and end below at 3. Strands that begin at a ring end below at 2 and 4.")

D, TOP = 0.62, 2.6


@figure("f14-hpfm-ordinals", size=(FULL, 1.95), alt=ALT)
def ordinals(a):
    def xs(x0, n):
        return [x0 + D * (2 + i - (n - 1) / 2) for i in range(n)]

    def points(x0, n, y, pos=None):
        for i, x in enumerate(xs(x0, n), 1):
            a.point((x, y), r=1.9)
            if pos:
                a.label((x, y), str(i), pos=pos, size="footnotesize", gap=5.0)

    def arrows(x0, g, n, y0, y1):
        for x, j in zip(xs(x0, len(g)), g):
            q = xs(x0, n)[j - 1]
            t = 0.12 / (y0 - y1)
            a.arrow((x + t * (q - x), y0 - 0.12), (q - t * (q - x), y1 + 0.12))

    points(0.0, 5, TOP, "above")
    points(0.0, 4, 0.0, "below")
    arrows(0.0, f, 4, TOP, 0.0)
    b = 3.9
    points(b, 5, TOP, "above")
    points(b, 2, TOP / 2)
    points(b, 4, 0.0, "below")
    arrows(b, onto, 2, TOP, TOP / 2)
    arrows(b, into, 4, TOP / 2, 0.0)
    s = 7.8
    up, low = xs(s, 5), xs(s, 4)
    for x in up[:4]:
        strand(a, [(x, TOP), (x, 2.1)])
    p = mul(a, up[0], up[1], 2.1, 0.33)
    q = mul(a, up[2], up[3], 2.1, 0.33)
    strand(a, [q, (q[0], 1.5)])
    strand(a, [(up[4], TOP), (up[4], 1.5)])
    r = mul(a, q[0], up[4], 1.5, 0.33)
    strand(a, down([p, (low[0], 0.8), (low[0], 0.0)]))
    strand(a, down([r, (low[2], 0.0)]))
    for x in (low[1], low[3]):
        strand(a, [(x, 0.55), (x, 0.0)])
        ring(a, (x, 0.55))
    for i, x in enumerate(up, 1):
        a.label((x, TOP), str(i), pos="above", size="footnotesize", gap=5.0)
    for i, x in enumerate(low, 1):
        a.label((x, 0.0), str(i), pos="below", size="footnotesize", gap=5.0)
    for x, tex in ((0.0, "f"), (b, r"5 \to 2 \to 4"), (s, r"\mu \otimes \eta \otimes \mu_3 \otimes \eta")):
        a.label((x + 2 * D, -0.95), tex, pos="center", size="small")
