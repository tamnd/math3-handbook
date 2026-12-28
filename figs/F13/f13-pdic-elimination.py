"""F13, Chapter 11, fig:pdic-elimination. Three derivations of the height omega, and the uses of the theorem that take their cuts away.
"""

from mhb.figlib import FULL, figure

Z = ()   # a code is a tuple of terms (index, argument), as in the package examples/F13/veblen


def cmp(x, y):
    for s, t in zip(x, y):
        if c := cmp_term(s, t):
            return c
    return (len(x) > len(y)) - (len(x) < len(y))


def cmp_term(s, t):
    c = cmp(s[0], t[0])
    return cmp(s[1], t[1]) if c == 0 else cmp(s[1], (t,)) if c < 0 else cmp((s,), t[1])


def phi(a, b):
    return b if len(b) == 1 and cmp(b[0][0], a) > 0 else ((a, b),)


def add(x, y):
    return tuple(t for t in x if cmp_term(t, y[0]) >= 0) + y if y else x


ONE = phi(Z, Z)
TWO = add(ONE, ONE)
W = phi(Z, ONE)


def eps(b):
    return phi(ONE, b)


# The bounds of the cut ranks, from below to above, and for each start the uses: (from, to, the exponent of the theorem).
RANK = [(Z, "0"), (W, r"\omega"), (add(W, ONE), r"\omega + 1"), (phi(Z, TWO), r"\omega^2")]
assert all(cmp(a, b) < 0 for (a, _), (b, _) in zip(RANK, RANK[1:]))
PLACE = {a: i for i, (a, _) in enumerate(RANK)}
WAYS = [[(W, Z, ONE)], [(add(W, ONE), W, Z), (W, Z, ONE)], [(phi(Z, TWO), Z, TWO)]]
NAME = {W: r"\omega", eps(W): r"\varphi_1(\omega) = \varepsilon_{\omega}", phi(Z, W): r"\varphi_0(\omega) = \omega^{\omega}",
        eps(phi(Z, W)): r"\varphi_1(\omega^{\omega}) = \varepsilon_{\omega^{\omega}}", phi(TWO, W): r"\varphi_2(\omega)"}
HEIGHTS = []
for way in WAYS:
    row = [W]
    for hi, lo, g in way:
        assert add(lo, phi(Z, g)) == hi   # the cut ranks go down from lo + omega^g to lo
        row.append(phi(g, row[-1]))
    assert way[-1][1] == Z and all(a in NAME for a in row)
    HEIGHTS.append(row)
assert HEIGHTS == [[W, eps(W)], [W, phi(Z, W), eps(phi(Z, W))], [W, phi(TWO, W)]]

HI = 3.3
ALT = ("To the left a vertical axis for the bound of the cut ranks, with four marks from below: 0, omega, omega plus 1, omega squared. A light level line belongs to each mark. Three columns stand on the right. "
       "In the first a box with the height omega stands at the mark omega, and one arrow, marked with gamma equal to 1, leads down to a box at 0 with the height epsilon omega. In the second a box with the height omega stands at omega plus 1. "
       "A short arrow with gamma equal to 0 leads to a box at omega with the height omega to the omega, and an arrow with gamma equal to 1 leads from there to a box at 0 with the epsilon number whose index is this height. "
       "In the third a box with the height omega stands at omega squared, and one long arrow with gamma equal to 2 leads down to a box at 0 with the value at omega of the function with index 2.")


@figure("f13-pdic-elimination", size=(FULL, HI), alt=ALT)
def elimination(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    ys = [0.55, 3.3, 5.05, 6.8]
    ax = 1.55
    c.arrow((ax, 0.2), (ax, h - 0.35), color="muted", width=0.6)
    c.text((0.1, h - 0.15), "cut ranks below", pos="right", size="footnotesize", color="muted", gap=0)
    for (a, t), y in zip(RANK, ys):
        c.segment((ax, y), (w - 0.1, y), color="light", width=0.7)
        c.label((ax - 0.2, y), t, pos="left", size="small", gap=0)
    for x, way, row in zip((3.35, 7.15, 11.05), WAYS, HEIGHTS):
        stops = [ys[PLACE[way[0][0]]]] + [ys[PLACE[lo]] for _, lo, _ in way]
        for y, a in zip(stops, row):
            bw = 0.55 if a == W else 1.55 if a != phi(TWO, W) else 0.8
            c.rounded_rect(x - bw, y - 0.32, x + bw, y + 0.32, 0.1, color="accent" if y == ys[0] else "ink", width=0.9, fill="white", layer=4)
            c.label((x, y), NAME[a], pos="center", size="small")
        for (_, _, g), p, q in zip(way, stops, stops[1:]):
            c.arrow((x, p - 0.36), (x, q + 0.38), color="accent", width=1.2)
            c.label((x + 0.12, (p + q) / 2), rf"\gamma = {len(g)}", pos="right", size="footnotesize", halo=True)
