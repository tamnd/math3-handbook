"""A7, Chapter 13, fig:grob-buchberger. Buchberger's algorithm on x^2 - y and x^3 - z in lex, pair by pair.

The program computes the S-polynomials and remainders of all pairs with integer coefficients and writes the rows of
the table from them. It checks the three new elements and that the pairs with the last one give 0.
"""

from mhb.figlib import WIDE, figure, tint

VARS = "xyz"


def clean(p):
    return {k: v for k, v in p.items() if v}


def shift(p, t, c):
    return {tuple(a + b for a, b in zip(k, t)): c * v for k, v in p.items()}


def minus(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) - v
    return clean(out)


def spair(f, g):
    a, b = max(f), max(g)
    top = tuple(map(max, a, b))
    return minus(shift(f, tuple(x - y for x, y in zip(top, a)), 1), shift(g, tuple(x - y for x, y in zip(top, b)), 1))


def rest(p, gs):
    r = {}
    while p:
        m = max(p)
        g = next((g for g in gs if all(a >= b for a, b in zip(m, max(g)))), None)
        if g is None:
            r[m] = p[m]
            p = {k: v for k, v in p.items() if k != m}
        else:
            p = minus(p, shift(g, tuple(a - b for a, b in zip(m, max(g))), p[m]))
    return r


def tex(p):
    if not p:
        return "0"
    out = ""
    for m in sorted(p, reverse=True):
        word = "".join(v if e == 1 else "%s^%d" % (v, e) for v, e in zip(VARS, m) if e)
        out += (" - " if out else "-") if p[m] < 0 else (" + " if out else "")
        assert abs(p[m]) == 1 and word
        out += word
    return out


G = [{(2, 0, 0): 1, (0, 1, 0): -1}, {(3, 0, 0): 1, (0, 0, 1): -1}]
ROWS = []
j = 1
while j < len(G):
    for i in range(j):
        s = spair(G[i], G[j])
        r = rest(s, G)
        new = ""
        if r:
            sign = r[max(r)]
            G.append({k: sign * v for k, v in r.items()})
            new = "g_%d = %s" % (len(G), tex(G[-1]))
        ROWS.append(((i + 1, j + 1), tex(s), tex(r), new))
    j += 1
assert [tex(g) for g in G] == ["x^2 - y", "x^3 - z", "xy - z", "xz - y^2", "y^3 - z^2"]
assert len(ROWS) == 10 and [p for p, _, _, new in ROWS if new] == [(1, 2), (1, 3), (2, 4)]
assert all(r == "0" for (a, b), _, r, _ in ROWS if b == 5)

ALT = ("A table with ten rows and the columns pair, S-polynomial, remainder and new element. Accent rows: pair (1, 2) with "
       "remainder -xy + z and new g3 = xy - z; pair (1, 3) with remainder xz - y^2 and new g4 = xz - y^2; pair (2, 4) with "
       "remainder y^3 - z^2 and new g5 = y^3 - z^2. The pairs (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5) and (4, 5) have remainder 0.")
COL = "accent"
H = 0.32
XS = [0.0, 1.9, 4.0, 6.0]


@figure("a7-grob-buchberger", size=(WIDE * 0.95, 3.3), alt=ALT)
def run(c):
    for x, head in zip(XS, ["pair", "S-polynomial", "remainder", "new element"]):
        c.text((x, 0.42), head, size="footnotesize", color="muted")
    c.segment((-0.5, 0.2), (7.0, 0.2), color="muted", width=0.5)
    for i, (pair, s, r, new) in enumerate(ROWS):
        y = -i * H
        col = COL if new else "ink"
        if new:
            c.region([(-0.5, y - H / 2), (7.0, y - H / 2), (7.0, y + H / 2), (-0.5, y + H / 2)], color=COL, k=0.88)
        for x, cell in zip(XS, ["(%d, %d)" % pair, s, r, new]):
            if cell:
                c.label((x, y), cell, pos="center", size="footnotesize", color=col)
