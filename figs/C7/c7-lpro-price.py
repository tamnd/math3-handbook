"""C7, Chapter 10, fig:lpro-price. The roads of a ring pay for the guards.

The program runs the method on the ring with the weights 3, 4, 2, 5 and checks the payments 3, 1, 1, 0, the cover a, b,
c, its cost 9 and that no town gets more than its weight."""

from mhb.figlib import FULL, figure, tint

W = {"a": 3, "b": 4, "c": 2, "d": 5}
ROADS = ["ab", "bc", "cd", "ad"]
left, pay = dict(W), {}
for e in ROADS:
    pay[e] = min(left[v] for v in e)
    for v in e:
        left[v] -= pay[e]
assert list(pay.values()) == [3, 1, 1, 0]
COVER = [v for v in W if left[v] == 0]
assert COVER == ["a", "b", "c"] and sum(W[v] for v in COVER) == 9 and left["d"] == 4

P = {"a": (0, 3), "b": (3, 3), "c": (3, 0), "d": (0, 0)}
SIDE = {"ab": "above", "bc": "right", "cd": "below", "ad": "left"}

ALT = ("(a) A square with the towns a, b, c, d and the weights 3, 4, 2, 5. The road ab pays 3, bc pays 1, cd pays 1 and ad "
       "pays 0. The towns a, b, c are filled and d is empty. (b) Four columns of the heights 3, 4, 2 and 5. The column a "
       "is filled by ab with 3. The column b is filled by ab with 3 and bc with 1. The column c is filled by bc with 1 "
       "and cd with 1. The column d has only 1 from cd and is empty above.")


@figure("c7-lpro-price", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def price(a, b):
    for e in ROADS:
        p, q = P[e[0]], P[e[1]]
        a.segment(p, q, color="accent" if pay[e] else "muted", width=0.7 + 0.6 * pay[e])
        a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(pay[e]), pos=SIDE[e], gap=5,
                color="accent" if pay[e] else "ink")
    for v, (x, y) in P.items():
        a.circle((x, y), 0.36, color="ink", width=0.8, fill=tint("accent", 0.55) if v in COVER else "white")
        a.label((x, y), rf"\mathrm{{{v}}}", pos="center")
    a.caption = "what each road pays"
    for i, v in enumerate(W):
        x, h = 1.5 * i, 0
        for e in ROADS:
            if v in e and pay[e]:
                b.polygon([(x, h), (x + 1.1, h), (x + 1.1, h + pay[e]), (x, h + pay[e])], fill=tint("accent", 0.7),
                          width=0.4)
                b.label((x + 0.55, h + pay[e] / 2), rf"\mathrm{{{e}}}{{:}}\,{pay[e]}", pos="center", size="footnotesize")
                h += pay[e]
        b.polygon([(x, 0), (x + 1.1, 0), (x + 1.1, W[v]), (x, W[v])], width=1.0)
        b.label((x + 0.55, 0), rf"\mathrm{{{v}}}", pos="below", gap=4)
        b.label((x + 0.55, W[v]), str(W[v]), pos="above", gap=3)
    b.caption = "what each town gets"
