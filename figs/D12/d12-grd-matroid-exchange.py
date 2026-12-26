"""D12, Chapter 7, fig:grd-matroid-exchange. The exchange axiom in the graphic matroid.

Six vertices. I is a forest with 2 edges and J is a forest with 4 edges. The program checks that both are
forests, finds the edges of J that join two different trees of I, checks that each one keeps I + e a forest and
that each edge of J that does not is inside one tree of I, and draws three panels: I with its trees shaded, J, and
I + e for the first such edge e.
"""

from mhb.figlib import FULL, figure, style, tint

POS = {0: (0, 1), 1: (1, 1.3), 2: (2, 1), 3: (0, 0), 4: (1, -0.3), 5: (2, 0)}
I = [(0, 1), (1, 4)]
J = [(0, 4), (1, 2), (3, 4), (4, 5)]


def comps(edges):
    p = list(range(6))

    def f(x):
        while p[x] != x:
            x = p[x]
        return x

    ok = True
    for u, v in edges:
        a, b = f(u), f(v)
        ok &= a != b
        p[a] = b
    return ok, f


okI, fI = comps(I)
okJ, _ = comps(J)
assert okI and okJ and len(J) > len(I)
GOOD = [e for e in J if fI(e[0]) != fI(e[1])]
assert GOOD == [(1, 2), (3, 4), (4, 5)]
assert all(comps(I + [e])[0] for e in GOOD)
assert all(fI(u) == fI(v) for u, v in J if (u, v) not in GOOD)
E = GOOD[0]

ALT = ("Three panels on the same six vertices. The first shows the forest I with the edges 0-1 and 1-4. The second "
       "shows the forest J with the edges 0-4, drawn dashed, 1-2, 3-4 and 4-5. The third shows I with the edge 1-2 "
       "of J added; it joins two trees of I, so it is still a forest.")


def draw(c, edges, extra=(), title="", dashed=()):
    for u, v in edges:
        c.segment(POS[u], POS[v], color="ink", width=style.CURVE, dash="dashed" if (u, v) in dashed else "solid")
    for u, v in extra:
        c.segment(POS[u], POS[v], color="accent", width=style.CURVE + 0.4)
    for v, p in POS.items():
        c.point(p, str(v), pos="above" if p[1] > 0.5 else "below", r=2.2, size="footnotesize")
    c.text((1, -0.85), title, pos="below", size="footnotesize")


@figure("d12-grd-matroid-exchange", size=(FULL, 1.7), panels=3, alt=ALT)
def exchange(a, b, c):
    draw(a, I, title="$I$, two edges")
    draw(b, J, title="$J$, four edges", dashed=[e for e in J if e not in GOOD])
    draw(c, I, [E], title="$I + e$, a forest")
