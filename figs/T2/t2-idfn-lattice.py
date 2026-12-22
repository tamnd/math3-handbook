"""T2, Chapter 3, fig:idfn-lattice. The 12 ideals of Z[sqrt(-5)] that divide (6).

The program lists all sublattices Z c(b + s) + Z ca of Z[s], s = sqrt(-5), that are ideals and contain 6. It checks that
there are 12, that they are the products p2^i p3^j p3'^k with i <= 2 and j, k <= 1, that a line joins two of them
exactly when the index is a prime number and one contains the other, and that six are principal.
"""

from mhb.figlib import WIDE, figure


def member(t, x):
    c, b, a = t
    return x[1] % c == 0 and (x[0] - x[1] // c * b * c) % (c * a) == 0


ALL = [(c, b, a) for c in range(1, 7) for a in range(1, 37) for b in range(a)
       if (b * b + 5) % a == 0 and member((c, b, a), (6, 0)) and member((c, b, a), (0, 6))]
assert len(ALL) == 12


def norm(t):
    return t[0] ** 2 * t[2]


def inside(s, t):
    """s is a subset of t."""
    c, b, a = s
    return member(t, (c * b, c)) and member(t, (c * a, 0))


def principal(t):
    return any(x * x + 5 * y * y == norm(t) and member(t, (x, y)) for x in range(-6, 7) for y in range(-2, 3))


P2, P3, P3B = (1, 1, 2), (1, 1, 3), (1, 2, 3)


def exponents(t):
    """The exponents of p2, p3 and p3' from the norm and the ideals that contain t."""
    two = {1: 0, 2: 1, 0: 2}[norm(t) % 4 if norm(t) % 2 == 0 else 1]
    return two, int(inside(t, P3)), int(inside(t, P3B))


E = {exponents(t): t for t in ALL}
assert set(E) == {(i, j, k) for i in range(3) for j in range(2) for k in range(2)}
assert all(norm(t) == 2 ** i * 3 ** (j + k) for (i, j, k), t in E.items())
EDGES = [(e, f) for e in E for f in E if sum(f) == sum(e) + 1 and all(x <= y for x, y in zip(e, f))]
assert {(e, f) for e, f in EDGES} == {(e, f) for e in E for f in E
                                      if inside(E[f], E[e]) and norm(E[f]) // norm(E[e]) in (2, 3)}
PRINCIPAL = {e for e, t in E.items() if principal(t)}
assert PRINCIPAL == {(0, 0, 0), (2, 0, 0), (0, 1, 1), (2, 1, 1), (1, 1, 0), (1, 0, 1)}

NAME = {(0, 0, 0): "(1)", (2, 0, 0): "(2)", (0, 1, 1): "(3)", (2, 1, 1): "(6)", (1, 1, 0): r"(\alpha)",
        (1, 0, 1): r"(\alpha')", (1, 0, 0): r"\mathfrak{p}_2", (0, 1, 0): r"\mathfrak{p}_3",
        (0, 0, 1): r"\mathfrak{p}_3'", (2, 1, 0): r"\mathfrak{p}_2^2\mathfrak{p}_3",
        (2, 0, 1): r"\mathfrak{p}_2^2\mathfrak{p}_3'", (1, 1, 1): r"\mathfrak{p}_2\mathfrak{p}_3\mathfrak{p}_3'"}
X = {(0, 0, 0): 0, (1, 0, 0): -2.4, (0, 1, 0): 0, (0, 0, 1): 2.4, (2, 0, 0): -3.6, (1, 1, 0): -1.2, (1, 0, 1): 1.2,
     (0, 1, 1): 3.6, (2, 1, 0): -2.4, (2, 0, 1): 0, (1, 1, 1): 2.4, (2, 1, 1): 0}
STEP, H, W = 1.35, 0.27, 0.62

ALT = ("Twelve ideals in five rows, joined by lines. Top: (1). Second row: p2, p3, p3'. Third row: (2), (alpha), "
       "(alpha'), (3). Fourth row: p2^2 p3, p2^2 p3', p2 p3 p3'. Bottom: (6). The six ideals (1), (2), (alpha), "
       "(alpha'), (3) and (6) stand in shaded boxes.")


@figure("t2-idfn-lattice", size=(WIDE, 3.0), alt=ALT)
def plot(c):
    at = {e: (X[e], -STEP * sum(e)) for e in E}
    for e, f in EDGES:
        c.segment((at[e][0], at[e][1] - H), (at[f][0], at[f][1] + H), color="muted", width=0.7)
    for e, (x, y) in at.items():
        if e in PRINCIPAL:
            box = [(x - W, y - H), (x + W, y - H), (x + W, y + H), (x - W, y + H)]
            c.region(box, color="accent", edge="accent", width=0.8)
        c.label((x, y), NAME[e], pos="center")
