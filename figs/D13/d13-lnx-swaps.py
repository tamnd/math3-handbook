"""D13, Chapter 2, fig:lnx-swaps. The graph of swaps of the poset 2 + 2 (a < b and c < d): one vertex for each linear
extension, and an edge when two extensions differ by a swap of two neighbours. Checked: the six extensions, the six
edges computed from the swaps, the label of each edge is the swapped pair, and no two edges cross."""

from itertools import permutations

from mhb.figlib import figure

LESS = {("a", "b"), ("c", "d")}
EXT = sorted("".join(p) for p in permutations("abcd") if all(p.index(x) < p.index(y) for x, y in LESS))
assert EXT == ["abcd", "acbd", "acdb", "cabd", "cadb", "cdab"]


def swap(w, i):
    return w[:i] + w[i + 1] + w[i] + w[i + 2:]


EDGES = sorted({tuple(sorted((u, swap(u, i)))) for u in EXT for i in range(3) if swap(u, i) in EXT})
assert EDGES == [("abcd", "acbd"), ("acbd", "acdb"), ("acbd", "cabd"), ("acdb", "cadb"), ("cabd", "cadb"),
                 ("cadb", "cdab")]
AT = {"abcd": (0, 0), "acbd": (1.3, 0), "cabd": (2.4, 0.7), "acdb": (2.4, -0.7), "cadb": (3.5, 0), "cdab": (4.8, 0)}


def pair(u, v):
    i = next(k for k in range(4) if u[k] != v[k])
    return "".join(sorted(u[i:i + 2]))


def crosses(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


assert not any(crosses(AT[e[0]], AT[e[1]], AT[f[0]], AT[f[1]]) for e in EDGES for f in EDGES if e < f)
assert [pair(u, v) for u, v in EDGES] == ["bc", "bd", "ac", "ac", "bd", "ad"]

ALT = ("Six words in boxes, joined by lines: abcd, acbd, cabd, acdb, cadb and cdab. The line from abcd to acbd swaps "
       "b and c. From acbd, one line goes up to cabd (swap a and c) and one down to acdb (swap b and d). From cabd "
       "and from acdb, lines go to cadb (swaps b and d, and a and c). The last line goes from cadb to cdab, a swap "
       "of a and d. The middle four words form a square.")


@figure("d13-lnx-swaps", size=(4.2, 1.5), aspect="equal", alt=ALT)
def swaps(c):
    for u, v in EDGES:
        c.segment(AT[u], AT[v], color="muted", width=0.8)
        mx, my = (AT[u][0] + AT[v][0]) / 2, (AT[u][1] + AT[v][1]) / 2
        c.text((mx, my), pair(u, v), size="scriptsize", color="accent", halo=True)
    for w, p in AT.items():
        c.rounded_rect(p[0] - 0.42, p[1] - 0.2, p[0] + 0.42, p[1] + 0.2, 0.06, color="ink", width=0.5, fill="white")
        c.text(p, w, size="footnotesize")
