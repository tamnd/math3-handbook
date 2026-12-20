"""T4, Chapter 6, fig:ecff-frobenius.

The 27 points of y^2 = x^3 + x + 1 over F_25 = F_5(t), with t^2 = 2. Top row: the 9 points of E(F_5), O included,
which the Frobenius endomorphism phi(x, y) = (x^5, y^5) fixes. Below a rule: the other 18 points in 9 pairs, each
drawn as P <-> phi(P), since phi swaps the two points of each pair.

The method: the program builds F_25 as pairs (a, b) = a + bt with t^2 = 2, lists the solutions of
y^2 = x^3 + x + 1, checks that there are 26 (so 27 points with O), that (a + bt)^5 = a - bt, that phi fixes exactly
the 8 affine points with coordinates in F_5, and that it pairs off the other 18 with no fixed point.
"""

from mhb.figlib import FULL, figure

PR = 5
ELS = [(a, b) for a in range(PR) for b in range(PR)]


def mul(x, y):
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % PR, (x[0] * y[1] + x[1] * y[0]) % PR)


def power(x, n):
    r = (1, 0)
    for _ in range(n):
        r = mul(r, x)
    return r


def on(x, y):
    x3 = mul(mul(x, x), x)
    return mul(y, y) == ((x3[0] + x[0] + 1) % PR, (x3[1] + x[1]) % PR)


PTS = [(x, y) for x in ELS for y in ELS if on(x, y)]
assert len(PTS) == 26
assert all(power(e, 5) == (e[0], (-e[1]) % PR) for e in ELS)


def phi(p):
    return tuple(power(c, 5) for c in p)


FIXED = [p for p in PTS if phi(p) == p]
assert sorted(FIXED) == sorted(p for p in PTS if p[0][1] == 0 and p[1][1] == 0) and len(FIXED) == 8
PAIRS = []
for p in PTS:
    if p not in FIXED and (phi(p), p) not in PAIRS:
        assert phi(p) in PTS and phi(p) != p and phi(phi(p)) == p
        PAIRS.append((p, phi(p)))
assert len(PAIRS) == 9


def fmt(e):
    a, b = e
    if b == 0:
        return str(a)
    tb = "t" if b == 1 else f"{b}t"
    return tb if a == 0 else f"{a}{{+}}{tb}"


def name(p):
    return f"({fmt(p[0])},{fmt(p[1])})"


ALT = ("Top: a row of nine labels, O and the eight points (0,1), (0,4), (2,1), (2,4), (3,1), (3,4), (4,2), (4,3) "
       "with coordinates in F_5. Below a thin rule: a three by three array of pairs, each two points with "
       "coordinates involving t joined by a double-headed arrow, for example (1,2t) and (1,3t), or (1+t,1+3t) and "
       "(1+4t,1+2t). In each pair the second point is the first with t replaced by -t.")


@figure("t4-ecff-frobenius", size=(FULL, 1.9), aspect="auto", alt=ALT)
def frobenius(c):
    c.view(0, 5.3, 0.05, 1.95)
    top = ["O"] + [name(p) for p in sorted(FIXED)]
    for i, s in enumerate(top):
        c.label((0.3 + 0.585 * i, 1.72), s, pos="center", size="scriptsize")
    c.segment((0.05, 1.47), (5.25, 1.47), color="muted", width=0.4)
    for k, (p, q) in enumerate(PAIRS):
        cx, cy = 0.88 + 1.77 * (k % 3), 1.15 - 0.42 * (k // 3)
        c.label((cx - 0.5, cy), name(p), pos="center", size="scriptsize")
        c.label((cx + 0.5, cy), name(q), pos="center", size="scriptsize")
        c.arrow((cx - 0.13, cy), (cx + 0.13, cy), color="accent", width=0.6, both=True)
