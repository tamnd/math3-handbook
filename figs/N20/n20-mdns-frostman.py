"""N20, Chapter 5, fig:mdns-frostman. A full load on 21 squares with the side 1/8, for s = 1, and the capacities level by level.

The program puts the load on the squares one after the other, as the proof does. It checks that no dyadic square carries more than its
capacity, that the total load is 7/8 in two orders, and that it is the sum of the sides of the maximal full squares.
"""

from mhb.figlib import FULL, figure

MARKED = [(x, y) for y in range(4) for x in range(4)] + [(6, 0), (7, 0), (6, 1), (7, 1), (5, 6)]


def full_load(order):
    load = [dict() for _ in range(4)]
    for x, y in order:
        t = min(2 ** j - load[j].get((x >> j, y >> j), 0) for j in range(4))
        for j in range(4):
            load[j][(x >> j, y >> j)] = load[j].get((x >> j, y >> j), 0) + t
    return load


LOAD = full_load(MARKED)
for loads in (LOAD, full_load(MARKED[::-1])):
    assert loads[3] == {(0, 0): 7}
    assert all(v <= 2 ** j for j in range(4) for v in loads[j].values())
FULLS = [(j, q) for j in (3, 2, 1, 0) for q, v in LOAD[j].items() if v == 2 ** j]
TOP = [(j, q) for j, q in FULLS if not any(i > j and (q[0] >> (i - j), q[1] >> (i - j)) == p for i, p in FULLS)]
assert sorted(2 ** j for j, _ in TOP) == [1, 2, 4] and len(MARKED) == 21
ALT = ("Two panels. (a) A square with a grid of 8 by 8. Sixteen marked squares fill the lower left quarter, four are at the lower right, "
       "and one is near the top. Each has the number 0 or 1, and thick lines show three full squares with the sides 1/2, 1/4 and 1/8. "
       "(b) A tree with four levels. The root has 7 of 8. The next level has 4 of 4, 2 of 4 and 1 of 4. Full squares have thick frames. "
       "At the lowest level the full squares are filled dots.")


@figure("n20-mdns-frostman", size=(FULL * 0.95, 2.35), panels=2, share=False, ratios=[1, 1.6], alt=ALT)
def draw(one, two):
    for k in range(9):
        w, col = (0.8, "ink") if k in (0, 8) else (0.35, "light")
        one.segment((k, 0), (k, 8), color=col, width=w)
        one.segment((0, k), (8, k), color=col, width=w)
    for x, y in MARKED:
        one.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=0.75)
        one.label((x + 0.5, y + 0.5), str(LOAD[0][(x, y)]), pos="center", size="footnotesize")
    for j, (x, y) in TOP:
        s = 2 ** j
        one.path([(x * s, y * s), (x * s + s, y * s), (x * s + s, y * s + s), (x * s, y * s + s)], color="accent", width=1.6,
                 closed=True)
    two.aspect = "auto"
    leaves = sorted(LOAD[0], key=lambda q: ((q[0] >> 2) + (q[1] >> 2) * 2, (q[0] >> 1) + (q[1] >> 1) * 4, q[1], q[0]))
    pos = [dict() for _ in range(4)]
    for i, q in enumerate(leaves):
        pos[0][q] = float(i)
    for j in (1, 2, 3):
        for q in LOAD[j]:
            xs = [p for r, p in pos[j - 1].items() if (r[0] >> 1, r[1] >> 1) == q]
            pos[j][q] = sum(xs) / len(xs)
    for j in range(3):
        for q, x in pos[j].items():
            two.segment((x, j), (pos[j + 1][(q[0] >> 1, q[1] >> 1)], j + 1), color="muted", width=0.5)
    for j in range(4):
        for q, x in pos[j].items():
            full = LOAD[j][q] == 2 ** j
            if j == 0:
                two.point((x, j), hollow=not full, color="accent", r=1.9)
                continue
            w, h = 0.98, 0.2
            two.path([(x - w, j - h), (x + w, j - h), (x + w, j + h), (x - w, j + h)], closed=True, fill="white",
                     color="accent" if full else "muted", width=1.5 if full else 0.6)
            two.label((x, j), f"{LOAD[j][q]}/{2 ** j}", pos="center", size="footnotesize")
    for j, t in enumerate((r"\tfrac18", r"\tfrac14", r"\tfrac12", "1")):
        two.label((-1.5, j), t, pos="left", gap=3)
    two.text((-1.5, 3.55), "side", pos="left")
