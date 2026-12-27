"""F8, Chapter 1, fig:mstr-closure. The closure of two points in a set, in a vector space over F_3, and in a chain.

The program computes the span of two independent vectors in F_3^3 and checks that it has 9 vectors. It checks that a
transposition that fixes the two points moves each other point of the set, and that steps to the next and to the
previous point reach each integer that is drawn.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

va, vb = (1, 0, 2), (0, 1, 1)
SPAN = {tuple((s * x + t * y) % 3 for x, y in zip(va, vb)) for s, t in product(range(3), repeat=2)}
assert len(SPAN) == 9 and va in SPAN and vb in SPAN and len(SPAN) < 27

DOTS = [(0.35, 1.75), (1.15, 1.95), (1.75, 1.45), (0.3, 0.95), (0.95, 1.3), (1.65, 0.75), (0.6, 0.35), (1.25, 0.25)]
PAIR = {4: "a", 5: "b"}
assert all(any(d != e for e in range(len(DOTS)) if e not in PAIR and e != d) for d in range(len(DOTS)) if d not in PAIR)

CHAIN = list(range(-1, 5))
reached = {0, 3}
for _ in CHAIN:
    reached |= {n + 1 for n in reached} | {n - 1 for n in reached}
assert set(CHAIN) <= reached

ALT = ("Three panels with two filled points a and b each. Left: a cloud of eight points, of which only a and b are "
       "colored. Middle: a tilted square with nine colored points in three rows of three, among them 0, a and b, and "
       "three plain points outside the square. Right: a vertical chain of six points with arrows upward, all colored, "
       "with a and b among them and dots above and below.")


@figure("f8-mstr-closure", size=(FULL * 0.95, 2.1), panels=3, alt=ALT)
def closure(p, q, r):
    for c in (p, q, r):
        for corner in ((0, 0), (2.6, 2.3)):       # the three panels keep the same size
            c.point(corner, r=0.1, color="white")

    for k, d in enumerate(DOTS):
        d = (d[0] + 0.25, d[1])
        if k in PAIR:
            p.point(d, r=2.6, color="accent")
            p.label(d, PAIR[k], pos="right", size="footnotesize", gap=3, color="accent")
        else:
            p.point(d, r=2.0, color="muted", hollow=True)
    p.caption = "an infinite set"

    o, e, f = (0.35, 0.45), (0.62, 0.12), (0.2, 0.5)

    def at(s, t):
        return (o[0] + s * e[0] + t * f[0], o[1] + s * e[1] + t * f[1])

    q.polygon([at(-0.35, -0.35), at(2.35, -0.35), at(2.35, 2.35), at(-0.35, 2.35)], fill=tint("accent", 0.88),
              color="ink", width=0.6)
    for s, t in product(range(3), repeat=2):
        name = {(0, 0): "0", (1, 0): "a", (0, 1): "b"}.get((s, t))
        filled = name in ("a", "b")
        q.point(at(s, t), r=2.6 if filled else 2.0, color="accent", hollow=not filled)
        if name:
            q.label(at(s, t), name, pos="right", size="footnotesize", gap=3, color="accent")
    for d in ((0.25, 2.1), (2.45, 0.35), (1.25, 0.1)):
        q.point(d, r=2.0, color="muted", hollow=True)
    q.caption = r"a space over $\mathbb{F}_3$"

    x, y0, dy = 1.3, 0.3, 0.34
    for n in CHAIN:
        filled = n in (0, 3)
        y = y0 + (n + 1) * dy
        r.point((x, y), r=2.6 if filled else 2.0, color="accent", hollow=not filled)
        if n + 1 in CHAIN:
            r.arrow((x, y + 0.07), (x, y + dy - 0.07), color="accent", width=0.7)
        if filled:
            r.label((x, y), "a" if n == 0 else "b", pos="right", size="footnotesize", gap=4, color="accent")
    r.label((x, y0 - 0.2), r"\vdots", pos="center", size="scriptsize", color="accent")
    r.label((x, y0 + 5 * dy + 0.26), r"\vdots", pos="center", size="scriptsize", color="accent")
    r.caption = r"the chain $(\mathbb{Z}, S)$"
