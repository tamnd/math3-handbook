"""A8, Chapter 4, fig:ctab-dihedral. The character tables of D_5 and D_6.

The program builds D_n (n = 5, 6) as the pairs (k, f) standing for r^k s^f with s r s = r^-1, finds the classes by
conjugation, and evaluates the characters: the linear ones (r -> +-1 when n is even, s -> +-1) and
psi_k(r^j) = 2 cos(2 pi jk/n), psi_k(r^j s) = 0. It checks the class sizes, that the rows are orthonormal, that
each column has the square sum |G|/|C|, and that 2 cos(2 pi/5) = phi - 1 and 2 cos(4 pi/5) = -phi with
phi = (1 + sqrt 5)/2.
"""

import math

from mhb.figlib import FULL, figure, tint

PHI = (1 + math.sqrt(5)) / 2
assert math.isclose(2 * math.cos(2 * math.pi / 5), PHI - 1) and math.isclose(2 * math.cos(4 * math.pi / 5), -PHI)


def dihedral(n):
    G = [(k, f) for f in (0, 1) for k in range(n)]

    def mul(a, b):
        return ((a[0] + (-1) ** a[1] * b[0]) % n, (a[1] + b[1]) % 2)

    def inv(a):
        return ((-a[0]) % n, 0) if a[1] == 0 else a

    classes = []
    for g in G:
        if not any(g in C for C in classes):
            classes.append({mul(mul(h, g), inv(h)) for h in G})
    return G, classes


def chars(n):
    lin = [lambda g: 1, lambda g: (-1) ** g[1]]
    if n % 2 == 0:
        lin += [lambda g: (-1) ** g[0], lambda g: (-1) ** (g[0] + g[1])]
    two = [lambda g, k=k: 0 if g[1] else 2 * math.cos(2 * math.pi * g[0] * k / n) for k in range(1, (n - 1) // 2 + 1)]
    return lin + two


def table(n, reps):
    G, classes = dihedral(n)
    cl = [next(C for C in classes if r in C) for r in reps]
    assert sorted(map(len, cl)) == sorted(map(len, classes)) and len(cl) == len(classes)
    T = [[chi(r) for r in reps] for chi in chars(n)]
    for a in T:
        for b in T:
            ip = sum(len(C) * x * y for C, x, y in zip(cl, a, b)) / (2 * n)
            assert math.isclose(ip, 1.0 if a is b else 0.0, abs_tol=1e-12)
    for j, C in enumerate(cl):
        assert math.isclose(sum(r[j] ** 2 for r in T), 2 * n / len(C))
    return [len(C) for C in cl], T


S5, T5 = table(5, [(0, 0), (1, 0), (2, 0), (0, 1)])
S6, T6 = table(6, [(0, 0), (3, 0), (1, 0), (2, 0), (0, 1), (1, 1)])
assert S5 == [1, 2, 2, 5] and S6 == [1, 1, 2, 2, 3, 3]


def tex(v):
    for val, t in ((PHI - 1, r"\varphi - 1"), (-PHI, r"-\varphi")):
        if math.isclose(v, val):
            return t
    assert math.isclose(v, round(v), abs_tol=1e-12)
    return str(round(v))


ALT = ("Two character tables side by side. Left, D 5: classes 1, r, r squared, s of sizes 1, 2, 2, 5; rows 1, 1, 1, "
       "1; 1, 1, 1, minus 1; 2, phi minus 1, minus phi, 0; 2, minus phi, phi minus 1, 0. Right, D 6: classes 1, r "
       "cubed, r, r squared, s, r s of sizes 1, 1, 2, 2, 3, 3; four rows of signs and two rows 2, minus 2, 1, minus "
       "1, 0, 0 and 2, 2, minus 1, minus 1, 0, 0. The cells with phi are shaded.")


def grid(c, x0, heads, sizes, names, T, cw):
    top, rh = 1.4, 0.45
    xs = [x0 + 0.75 + cw * (j + 0.5) for j in range(len(heads))]
    for x, h, s in zip(xs, heads, sizes):
        c.label((x, top), h, pos="center", size="footnotesize")
        c.label((x, top - 0.38), str(s), pos="center", size="scriptsize", color="muted")
    line = top - 0.62
    c.segment((x0, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 0.75, top + 0.25), (x0 + 0.75, line - rh * len(T)), color="muted", width=0.4)
    for i, (name, row) in enumerate(zip(names, T)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.38, y), name, pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            t = tex(v)
            if "varphi" in t:
                c.region([(x - cw / 2 + 0.05, y - rh / 2 + 0.04), (x + cw / 2 - 0.05, y - rh / 2 + 0.04),
                          (x + cw / 2 - 0.05, y + rh / 2 - 0.04), (x - cw / 2 + 0.05, y + rh / 2 - 0.04)],
                         color="accent", k=0.85)
            c.label((x, y), t, pos="center", size="footnotesize")


@figure("a8-ctab-dihedral", size=(FULL, 2.2), alt=ALT)
def dihedral_tables(c):
    grid(c, 0.0, ["1", "r", "r^2", "s"], S5, [r"\chi_1", r"\chi_2", r"\psi_1", r"\psi_2"], T5, 1.05)
    grid(c, 6.0, ["1", "r^3", "r", "r^2", "s", "rs"], S6,
         [r"\chi_1", r"\chi_2", r"\chi_3", r"\chi_4", r"\psi_1", r"\psi_2"], T6, 0.85)
    c.label((2.85, 1.95), "D_5", pos="center", size="footnotesize", color="accent")
    c.label((9.3, 1.95), "D_6", pos="center", size="footnotesize", color="accent")
