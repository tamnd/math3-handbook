"""F13, Chapter 1, fig:hilp-equations. The closed terms with at most five signs, sorted by their number of signs S, on
both sides of a square, and the equations that have a derivation. The program lists the terms, closes the instances of
the axioms under the rules (all terms with at most five signs), and checks that the derivable equations are the ones
with the same number of signs S on both sides: 83 of 289.
"""

from itertools import product

from mhb.figlib import WIDE, figure

N = 5


def terms(n):
    """The closed terms with n signs 0, S, +."""
    if n == 1:
        return ["0"]
    out = [("S", t) for t in terms(n - 1)] if n > 1 else []
    for a in range(1, n - 1):
        out += [("+", t, u) for t in terms(a) for u in terms(n - 1 - a)]
    return out


def size(t):
    return 1 if t == "0" else 1 + sum(size(x) for x in t[1:])


def count(t):
    return 0 if t == "0" else (t[0] == "S") + sum(count(x) for x in t[1:])


def tex(t, outer=True):
    if t == "0":
        return "0"
    if t[0] == "S":
        return "S" + tex(t[1], False)
    s = tex(t[1], False) + "+" + tex(t[2], False)
    return s if outer else "(" + s + ")"


assert [len(terms(n)) for n in range(1, 6)] == [1, 1, 2, 4, 9]
ALL = sorted((t for n in range(1, N + 1) for t in terms(n)), key=lambda t: (count(t), size(t), tex(t)))
SET = set(ALL)
assert len(ALL) == 17


def close():
    """All equations with a derivation in which each term has at most five signs."""
    eq = {(t, t) for t in ALL}
    eq |= {(("+", t, "0"), t) for t in ALL if ("+", t, "0") in SET}
    eq |= {(("+", t, ("S", u)), ("S", ("+", t, u))) for t, u in product(ALL, ALL) if ("+", t, ("S", u)) in SET}
    while True:
        new = {(b, a) for a, b in eq} | {(a, d) for a, b in eq for c, d in eq if b == c}
        new |= {(("S", a), ("S", b)) for a, b in eq}
        new |= {(("+", a, v), ("+", b, v)) for a, b in eq for v in ALL}
        new |= {(("+", v, a), ("+", v, b)) for a, b in eq for v in ALL}
        new = {(a, b) for a, b in new if a in SET and b in SET}
        if new <= eq:
            return eq
        eq |= new


DER = close()
assert DER == {(a, b) for a, b in product(ALL, ALL) if count(a) == count(b)}
assert len(DER) == 83 and len(ALL) ** 2 - 83 == 206
BLOCKS = [sum(count(t) == k for t in ALL) for k in range(5)]
assert sum(BLOCKS) == 17 and sum(b * b for b in BLOCKS) == 83

ALT = (f"A square of 17 by 17 cells. The rows and the columns are the closed terms with at most five signs, sorted by "
       f"their number of signs S. The dark cells form five square blocks along the diagonal, with {BLOCKS[0]}, "
       f"{BLOCKS[1]}, {BLOCKS[2]}, {BLOCKS[3]} and {BLOCKS[4]} rows, for the numbers 0 to 4. All other cells are "
       "empty. One of the empty cells, in the row of 0 and the first column of the second block, has a mark: it is the "
       "equation 0 = S0.")

HI = 2.95


@figure("f13-hilp-equations", size=(WIDE, HI), alt=ALT)
def equations(c):
    W, H = (WIDE - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    d = 0.37
    x0, y1 = 2.0, H - 0.75
    n = len(ALL)
    row = {t: i for i, t in enumerate(ALL)}
    for i, a in enumerate(ALL):
        c.label((x0, y1 - (i + 0.5) * d), tex(a), pos="left", size="scriptsize", gap=2)
    for a, b in DER:
        i, j = row[a], row[b]
        c.polygon([(x0 + j * d, y1 - i * d), (x0 + (j + 1) * d, y1 - i * d), (x0 + (j + 1) * d, y1 - (i + 1) * d),
                   (x0 + j * d, y1 - (i + 1) * d)], fill="accent", color=None)
    for i in range(n + 1):
        c.segment((x0 + i * d, y1), (x0 + i * d, y1 - n * d), color="light", width=0.4)
        c.segment((x0, y1 - i * d), (x0 + n * d, y1 - i * d), color="light", width=0.4)
    s = 0
    for k, b in enumerate(BLOCKS):
        c.brace((x0 + s * d + 0.03, y1 + 0.05), (x0 + (s + b) * d - 0.03, y1 + 0.05), str(k), size="footnotesize",
                amplitude=3)
        s += b
    c.text((x0 - 0.1, y1 + 0.36), "number of signs $S$", pos="left", size="scriptsize", color="muted")
    i, j = row["0"], row[("S", "0")]
    assert (("0"), ("S", "0")) not in DER and i == 0 and j == BLOCKS[0]
    c.polygon([(x0 + j * d, y1), (x0 + (j + 1) * d, y1), (x0 + (j + 1) * d, y1 - d), (x0 + j * d, y1 - d)],
              color="ink", width=1.0)
    right = x0 + n * d
    c.arrow((right + 0.25, y1 - 0.5 * d), (x0 + (j + 1) * d + 0.05, y1 - 0.5 * d), width=0.6)
    c.label((right + 0.25, y1 - 0.5 * d), "0 = S0", pos="right", size="footnotesize", gap=1.5)
