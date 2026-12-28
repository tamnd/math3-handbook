"""A15, Chapter 8, fig:pslq-automorphisms. The three groups of order 720 between PSL_2(9) and PGammaL_2(9), with maps that generate them."""

from mhb.figlib import WIDE, figure

# F_9 = {r + si} as pairs (r, s); the point at infinity is None
F9 = [(r, s) for r in range(3) for s in range(3)]
ZETA = (1, 1)


def mul(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3)


def close(gens):
    one = tuple(range(10))
    seen, new = {one}, [one]
    while new:
        new = [h for h in {tuple(s[x] for x in g) for g in new for s in gens} if h not in seen]
        seen.update(new)
    return seen


def perm(f):
    return tuple(F9.index(f(x)) for x in F9) + (9,)


INV = {a: b for a in F9 for b in F9 if mul(a, b) == (1, 0)}
SWAP = tuple(9 if x == (0, 0) else F9.index(tuple(-t % 3 for t in INV[x])) for x in F9) + (0,)  # x -> -1/x
SHIFT = [perm(lambda x, b=b: ((x[0] + b[0]) % 3, (x[1] + b[1]) % 3)) for b in ((1, 0), (0, 1))]
DELTA, PHI = perm(lambda x: mul(ZETA, x)), perm(lambda x: mul(x, mul(x, x)))
BOTH = perm(lambda x: mul(ZETA, mul(x, mul(x, x))))
G = close([SWAP, *SHIFT])
ABOVE = [close([SWAP, *SHIFT, s]) for s in (DELTA, PHI, BOTH)]
assert len(G) == 360 and [len(a) for a in ABOVE] == [720] * 3 and len({frozenset(a) for a in ABOVE}) == 3
assert all(len(close([SWAP, *SHIFT, *t])) == 1440 for t in ((DELTA, PHI), (PHI, DELTA), (BOTH, DELTA)))
ALT = ("A diagram of five groups. At the bottom is PSL2(9), isomorphic to A6, with the order 360. Above it are PGL2(9), S6 and M10 from left to right, with the order 720. "
       "On top is PGammaL2(9) with the order 1440. The lines from the bottom have the labels zeta x, x cubed and zeta x cubed, and the lines to the top have the labels x cubed, zeta x and zeta x.")


@figure("a15-pslq-automorphisms", size=(WIDE, 2.7), alt=ALT)
def automorphisms(c):
    low, top = (0, 0), (0, 4.0)
    mid = [(-3.2, 2.0), (0, 2.0), (3.2, 2.0)]
    names = [r"\mathrm{PGL}_2(9)", "S_6", "M_{10}"]
    down, up = [r"\zeta x", "x^3", r"\zeta x^3"], ["x^3", r"\zeta x", r"\zeta x"]
    for k, m in enumerate(mid):
        for (p, q), t in (((low, m), down[k]), ((m, top), up[k])):
            c.segment((p[0] + 0.2 * (q[0] - p[0]), p[1] + 0.2 * (q[1] - p[1])), (p[0] + 0.8 * (q[0] - p[0]), p[1] + 0.8 * (q[1] - p[1])), color="muted", width=0.9)
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), t, pos="center", size="small", color="accent", halo=True)
        c.label(m, names[k], pos="center")
    c.label(low, r"\mathrm{PSL}_2(9) \cong A_6", pos="center")
    c.label(top, r"\mathrm{P}\Gamma\mathrm{L}_2(9)", pos="center")
    for y, t in ((0, "360"), (2.0, "720"), (4.0, "1440")):
        c.label((5.4, y), t, pos="center", size="small", color="muted")
