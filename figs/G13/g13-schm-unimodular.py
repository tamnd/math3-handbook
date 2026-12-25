"""G13, Chapter 3, fig:schm-unimodular. The 12 points of the projective line over Z/6 as a grid.

The program lists the unimodular vectors over Z/6 up to units, sorts the classes by their reductions modulo 2 and modulo 3,
and marks the classes in which no entry is a unit.
"""

from math import gcd

from mhb.figlib import WIDE, figure, tint

M = 6
UNITS = [u for u in range(M) if gcd(u, M) == 1]


def points(m):
    seen, out = set(), []
    for a in [1] + [x for x in range(m) if x != 1]:
        for b in range(m):
            if gcd(gcd(a, b), m) == 1 and (a, b) not in seen:
                out.append((a, b))
                seen |= {(u * a % m, u * b % m) for u in range(m) if gcd(u, m) == 1}
    return out


def reduce(v, p):
    """The class of v modulo the prime p, with first nonzero entry 1."""
    a, b = v[0] % p, v[1] % p
    s = pow(a or b, -1, p)
    return a * s % p, b * s % p


ROWS, COLS, ALL = points(2), points(3), points(M)
assert (len(ROWS), len(COLS), len(ALL)) == (3, 4, 12)
GRID = {(reduce(v, 2), reduce(v, 3)): v for v in ALL}
assert len(GRID) == 12
MARKED = {k for k, v in GRID.items() if not any(x in UNITS for x in v)}
assert {GRID[k] for k in MARKED} == {(2, 3), (3, 2)}, [GRID[k] for k in MARKED]

W, H = 1.7, 0.85
ALT = ("A grid with 3 rows for the points (1 : 0), (1 : 1), (0 : 1) over F_2 and 4 columns for the points (1 : 0), (1 : 1), (1 : 2), "
       "(0 : 1) over F_3. Each of the 12 cells shows a vector over Z/6. Two cells are shaded: "
       + " and ".join("({} : {})".format(*GRID[k]) for k in sorted(MARKED)) + ".")


@figure("g13-schm-unimodular", size=(WIDE, 1.9), alt=ALT)
def grid(c):
    for i, r in enumerate(ROWS):
        y = -H * i
        c.label((-0.25, y - H / 2), "({} : {})".format(*r), pos="left", size="footnotesize", gap=3)
        for j, s in enumerate(COLS):
            x = W * j
            c.polygon([(x, y), (x + W, y), (x + W, y - H), (x, y - H)], color="muted", width=0.5,
                      fill=tint("accent", 0.65) if (r, s) in MARKED else None)
            c.label((x + W / 2, y - H / 2), "({} : {})".format(*GRID[r, s]), pos="center", size="small")
    for j, s in enumerate(COLS):
        c.label((W * j + W / 2, 0.1), "({} : {})".format(*s), pos="above", size="footnotesize", gap=3)
    c.label((-1.45, -1.5 * H), r"\mathbb{F}_2", pos="left", size="footnotesize", color="accent", gap=3)
    c.label((2 * W, 0.65), r"\mathbb{F}_3", pos="above", size="footnotesize", color="accent", gap=1)
