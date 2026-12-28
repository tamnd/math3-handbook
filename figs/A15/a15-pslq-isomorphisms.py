"""A15, Chapter 8, fig:pslq-isomorphisms. The small groups PSL_n(q) by their orders, and the isomorphisms with alternating and symmetric groups."""

from math import factorial, gcd

from mhb.figlib import FULL, figure


def order(n, q):
    out = q ** (n * (n - 1) // 2)
    for i in range(2, n + 1):
        out *= q ** i - 1
    return out // gcd(n, q - 1)


# order: the groups from left to right as (column, n, q)
ROWS = [(6, [(0, 2, 2), (4, "S", 3)]), (12, [(0, 2, 3), (4, "A", 4)]), (60, [(0, 2, 4), (1, 2, 5), (4, "A", 5)]), (168, [(0, 2, 7), (2, 3, 2)]),
        (360, [(0, 2, 9), (4, "A", 6)]), (504, [(0, 2, 8)]), (660, [(0, 2, 11)]), (1092, [(0, 2, 13)]), (5616, [(2, 3, 3)]), (20160, [(2, 3, 4), (3, 4, 2), (4, "A", 8)])]
for m, groups in ROWS:
    for _, n, q in groups:
        assert m == (factorial(q) if n == "S" else factorial(q) // 2 if n == "A" else order(n, q))
assert sorted(q for _, g in ROWS for _, n, q in g if n == 2) == [2, 3, 4, 5, 7, 8, 9, 11, 13]
ALT = ("A table with ten rows, one for each order. 6: PSL2(2) and S3. 12: PSL2(3) and A4. 60: PSL2(4), PSL2(5) and A5. 168: PSL2(7) and PSL3(2). 360: PSL2(9) and A6. "
       "504, 660 and 1092: PSL2(8), PSL2(11) and PSL2(13), each without a partner. 5616: PSL3(3). 20160: PSL3(4), PSL4(2) and A8. "
       "In each row lines join neighbours, but between PSL3(4) and PSL4(2) the line is dashed and has a cross. The names in the rows 6 and 12 are grey, because these groups are not simple.")


@figure("a15-pslq-isomorphisms", size=(FULL, 3.3), alt=ALT)
def isomorphisms(c):
    dy, col = 0.72, [2.2, 4.6, 6.9, 9.8, 12.0]
    for r, (m, groups) in enumerate(ROWS):
        y = -dy * r
        c.label((0.45, y), str(m), pos="left", size="small", color="muted", gap=0.0)
        for i, (k, n, q) in enumerate(groups):
            simple = m >= 60
            c.label((col[k], y), f"{n}_{{{q}}}" if isinstance(n, str) else rf"\mathrm{{PSL}}_{n}({q})", pos="center", size="small", color="ink" if simple else "muted")
            if i:
                j, *_ = groups[i - 1]
                p, e = col[j] + 0.85, col[k] - (0.4 if isinstance(n, str) else 0.85)
                if (n, q) == (4, 2):
                    c.segment((p, y), (e, y), color="ink", width=0.9, dash="dashed")
                    for s in (1, -1):
                        c.segment(((p + e) / 2 - 0.15, y - 0.17 * s), ((p + e) / 2 + 0.15, y + 0.17 * s), color="ink", width=1.2)
                else:
                    c.segment((p, y), (e, y), color="accent", width=1.4)
