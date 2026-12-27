"""C7, Chapter 10, fig:lpro-facility. The shares of two shops, and the detour with three parts.

The program checks the shares at the time 4, their sums, which are the opening costs, and the lengths 5, 1 and 3 of the
detour and 9 of the direct way."""

from mhb.figlib import FULL, figure, tint

PLACE = {1: (4, 5), 3: (2, 3)}
SHOP = {1: (3, 3), 2: (3, 5), 5: (0, 0)}
COST = {1: 4, 3: 4}
dist = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
SHARE = {(i, j): max(0, 4 - dist(PLACE[i], SHOP[j])) for i in PLACE for j in (1, 2)}
assert SHARE == {(1, 1): 1, (1, 2): 3, (3, 1): 3, (3, 2): 1}
assert all(sum(SHARE[i, j] for j in (1, 2)) == COST[i] for i in PLACE)
assert (dist(SHOP[5], PLACE[3]), dist(PLACE[3], SHOP[1]), dist(SHOP[1], PLACE[1])) == (5, 1, 3)
assert dist(SHOP[5], PLACE[1]) == 9 <= 5 + 1 + 3

ALT = ("(a) The places 1 and 3 are squares above, and the shops 1 and 2 are circles below. The line from the shop 1 to the "
       "place 1 has the number 1, from the shop 1 to the place 3 the number 3, from the shop 2 to the place 1 the number "
       "3, and from the shop 2 to the place 3 the number 1. (b) Thick lines go from the shop 5 to the place 3 with the "
       "length 5, from there to the shop 1 with the length 1, and from there to the place 1 with the length 3. A dashed "
       "line goes from the shop 5 to the place 1 with the length 9. The place 1 is filled, and the place 3 is empty.")


def place(c, p, i, full=False, h=0.36):
    x, y = p
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)],
              fill=tint("accent", 0.55) if full else "white", width=0.9)
    c.label(p, str(i), pos="center")


def shop(c, p, j, r=0.34):
    c.circle(p, r, color="ink", width=0.9, fill="white")
    c.label(p, str(j), pos="center")


@figure("c7-lpro-facility", size=(FULL, 2.2), panels=2, alt=ALT)
def facility(a, b):
    top, low = {1: (0, 3.6), 3: (3.6, 3.6)}, {1: (0, 0), 2: (3.6, 0)}
    for (i, j), s in SHARE.items():
        p, q = low[j], top[i]
        a.segment(p, q, color="accent", width=0.7 * s)
        t = 0.5 if p[0] == q[0] else 0.27
        side = {(1, 1): "left", (3, 2): "right", (3, 1): "above left", (1, 2): "above right"}[i, j]
        a.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(s), pos=side, gap=3)
    for i, p in top.items():
        place(a, p, i, full=True)
        a.text(p, f"cost {COST[i]}", pos="above", gap=13)
    for j, p in low.items():
        shop(a, p, j)
    a.caption = "shares at the time 4"
    S, T, U, V = SHOP[5], PLACE[3], SHOP[1], PLACE[1]
    for p, q, side in ((S, T, "above left"), (T, U, "above"), (U, V, "right")):
        b.segment(p, q, color="accent", width=2.0)
        b.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(dist(p, q)), pos=side, gap=3.5)
    bend = [((1 - t) ** 2 * S[0] + 2 * t * (1 - t) * 5.6 + t * t * V[0],
             (1 - t) ** 2 * S[1] + 2 * t * (1 - t) * 1.2 + t * t * V[1]) for t in (k / 40 for k in range(41))]
    b.path(bend, color="ink", width=0.8, dash="dashed")
    b.label(bend[20], "9", pos="below right", gap=3)
    place(b, V, 1, full=True)
    place(b, T, 3)
    shop(b, S, 5)
    shop(b, U, 1)
    b.caption = "the way of the shop 5"
