"""D13, Chapter 3, fig:odm-cycle. The alternating cycle (a1, b1), (a2, b2), (a3, b3) of S_3. Solid accent lines: the
relations a_i < b_{i+1}; light lines: the other relations of S_3; dashed arrows: b_i to a_i. Checked: each pair
(a_i, b_i) is incomparable, a_i < b_{i+1} holds for i = 1, 2, 3 (indices modulo 3), and the six arcs form one directed
cycle."""

from mhb.figlib import figure

N = 3
LESS = {(("a", i), ("b", j)) for i in range(1, N + 1) for j in range(1, N + 1) if i != j}
NEXT = {i: i % N + 1 for i in range(1, N + 1)}
for i in range(1, N + 1):
    assert (("a", i), ("b", i)) not in LESS and (("b", i), ("a", i)) not in LESS
    assert (("a", i), ("b", NEXT[i])) in LESS
ARCS = {("b", i): ("a", i) for i in range(1, N + 1)} | {("a", i): ("b", NEXT[i]) for i in range(1, N + 1)}
v, seen = ("b", 1), []
while v not in seen:
    seen.append(v)
    v = ARCS[v]
assert v == ("b", 1) and len(seen) == 2 * N

GAP, H = 1.0, 1.4
POS = {("a", i): (GAP * (i - 1), 0) for i in range(1, N + 1)} | {("b", i): (GAP * (i - 1), H) for i in range(1, N + 1)}

ALT = ("The poset S_3 with a_1, a_2, a_3 in a lower row and b_1, b_2, b_3 above them. Three solid lines in the accent "
       "color join a_1 to b_2, a_2 to b_3 and a_3 to b_1. The other three relations of S_3 are light grey lines. "
       "Three dashed arrows go down from b_1 to a_1, from b_2 to a_2 and from b_3 to a_3.")


@figure("d13-odm-cycle", size=(2.6, 2.0), aspect="equal", alt=ALT)
def cycle(c):
    for x, y in sorted(LESS):
        on = y == ("b", NEXT[x[1]])
        c.segment(POS[x], POS[y], color="accent" if on else "light", width=1.1 if on else 0.7)
    for i in range(1, N + 1):
        (x, y0), (_, y1) = POS[("b", i)], POS[("a", i)]
        c.arrow((x, y0 - 0.12), (x, y1 + 0.12), color="ink", dash="dashed", width=0.9)
    for (kind, i), p in POS.items():
        c.point(p, label=f"{kind}_{i}", pos="below" if kind == "a" else "above", r=2.2)
