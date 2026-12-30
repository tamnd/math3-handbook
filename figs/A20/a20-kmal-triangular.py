"""A20, Chapter 2, fig:kmal-triangular. The degrees (k_1, k_2) of the big algebra for sl_3 with |k_1|, |k_2| <= 3.
The degree 0 is h; the nonzero degrees of the positive and negative quadrant are those of the free Lie algebras on e_1,
e_2 and on f_1, f_2 (thm:kmal-big-algebra), whose dimensions the program gets from Witt's formula. The program computes
the dimension of each degree of g(A) by the method of Section 2.8 (exact fractions). A filled dot is a root; a hollow
dot is a degree where the free Lie algebra is not zero but g(A) is zero, so r is the whole degree. Checked: the roots
are the six degrees +-(1, 0), +-(0, 1), +-(1, 1), and there are 16 hollow dots. The degrees with mixed signs are
zero by thm:kmal-big-algebra."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
from math import factorial, gcd  # noqa: E402


def _sub(beta, i):
    """beta - alpha_i, or None when it is not a degree of n_- of positive height."""
    t = list(beta)
    t[i] -= 1
    return tuple(t) if min(t) >= 0 and sum(t) > 0 else None


def degrees(a, hmax):
    """The dimension of every degree -beta of n_- of g(A) with ht beta <= hmax, by the method of Section 2.8: the
    candidates [f_i, b], stored as their images [e_j, [f_i, b]], reduced exactly with fractions (lem:kmal-vacuum: a
    combination is 0 exactly when all its images are 0)."""
    n = len(a)
    unit = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    sp = {u: {"img": [None], "f": {}} for u in unit}

    def dim(beta):
        return len(sp[beta]["img"]) if beta in sp else 0

    def apply_f(i, gamma, vec):
        t = list(gamma)
        t[i] += 1
        target = tuple(t)
        out = [Fraction(0)] * dim(target)
        for k, c in enumerate(vec):
            if c:
                for r, x in enumerate(sp[target]["f"][(i, k)]):
                    out[r] += c * x
        return out

    for h in range(2, hmax + 1):
        for beta in sorted(_compositions(n, h)):
            js = [j for j in range(n) if _sub(beta, j) is not None]
            rows, chosen, coords = [], [], {}
            for i in range(n):
                g = _sub(beta, i)
                if g is None:
                    continue
                for k in range(dim(g)):
                    parts = []
                    for j in js:
                        v = [Fraction(0)] * dim(_sub(beta, j))
                        if j == i:                                # delta_ij [alpha_i^vee, b]
                            v[k] -= sum(a[i][m] * g[m] for m in range(n))
                        if sum(g) == 1:
                            if g == unit[j]:                      # [f_i, alpha_j^vee] = a_ji f_i
                                v[0] += a[j][i]
                        elif _sub(g, j) is not None:              # [f_i, [e_j, b]]
                            for r, x in enumerate(apply_f(i, _sub(g, j), sp[g]["img"][k][j])):
                                v[r] += x
                        parts.append(v)
                    flat = [x for p in parts for x in p]
                    coef = {}
                    for piv, rv, rc in rows:
                        if flat[piv]:
                            c = flat[piv] / rv[piv]
                            flat = [x - c * y for x, y in zip(flat, rv)]
                            for t, y in rc.items():
                                coef[t] = coef.get(t, 0) + c * y
                    if any(flat):
                        m = len(chosen)
                        chosen.append(dict(zip(js, parts)))
                        rc = {t: -y for t, y in coef.items()}
                        rc[m] = Fraction(1)
                        rows.append((next(p for p, x in enumerate(flat) if x), flat, rc))
                        coef = {m: Fraction(1)}
                    coords[(i, k)] = coef
            sp[beta] = {"img": chosen, "f": {key: [Fraction(c.get(t, 0)) for t in range(len(chosen))]
                                             for key, c in coords.items()}}
    return {beta: dim(beta) for beta in sp}


def _compositions(n, h):
    if n == 1:
        return [(h,)]
    return [(k,) + rest for k in range(h + 1) for rest in _compositions(n - 1, h - k)]


def free_dim(p, q):
    """Witt's formula: the dimension of the degree (p, q) of the free Lie algebra on two letters."""
    s = p + q
    g = gcd(p, q)
    tot = 0
    for d in range(1, g + 1):
        if g % d == 0:
            tot += _mobius(d) * factorial(s // d) // (factorial(p // d) * factorial(q // d))
    assert tot % s == 0
    return tot // s


def _mobius(d):
    out, m, f = 1, d, 2
    while f * f <= m:
        if m % f == 0:
            m //= f
            if m % f == 0:
                return 0
            out = -out
        f += 1
    return -out if m > 1 else out


A = ((2, -1), (-1, 2))
TOP = 3
DIMS = degrees(A, 2 * TOP)
BOX = [(p, q) for p in range(TOP + 1) for q in range(TOP + 1) if (p, q) != (0, 0)]
ROOTS = [b for b in BOX if DIMS.get(b, 0)]
HOLLOW = [b for b in BOX if free_dim(*b) and not DIMS.get(b, 0)]
assert sorted(ROOTS) == [(0, 1), (1, 0), (1, 1)] and all(DIMS[b] == 1 for b in ROOTS)
assert len(HOLLOW) == 8 and (2, 0) not in HOLLOW and (3, 3) in HOLLOW
assert all(free_dim(*b) >= DIMS.get(b, 0) for b in BOX)
ROOTS += [(-p, -q) for p, q in ROOTS]              # the Chevalley involution maps degree beta to -beta
HOLLOW += [(-p, -q) for p, q in HOLLOW]

ALT = ("A square grid of the points (k1, k2) with coordinates from -3 to 3. The upper right quadrant is shaded and "
       "labelled n tilde plus, the lower left quadrant is shaded and labelled n tilde minus, and a small square at the "
       "origin stands for h. Filled dots sit at (1, 0), (0, 1), (1, 1) and at their negatives. Hollow dots fill the "
       "rest of the two quadrants, except the points (2, 0), (3, 0), (0, 2), (0, 3) and their negatives, which are "
       "empty. The other two quadrants are empty.")


@figure("a20-kmal-triangular", size=(FULL, 3.0), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = TOP + 0.45
    c.view(-m - 0.3, m + 0.3, -m - 0.3, m + 0.3)
    for s in (1, -1):
        c.region([(-0.3 * s, -0.3 * s), (m * s, -0.3 * s), (m * s, m * s), (-0.3 * s, m * s)], color="accent", k=0.88)
    c.segment((-m, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -m), (0, m), color="muted", width=0.5)
    c.label((m, 0), "k_1", pos="right", size="footnotesize")
    c.label((0, m), "k_2", pos="above", size="footnotesize")
    for b in ROOTS:
        c.point(b, r=2.4)
    for b in HOLLOW:
        c.point(b, r=1.9, hollow=True)
    s = 0.3
    c.polygon([(-s, -s), (s, -s), (s, s), (-s, s)], fill="white", width=0.8)
    c.label((s, -s), r"\mathfrak{h}", pos="below right", size="footnotesize")
    c.label((m, m), r"\tilde{\mathfrak{n}}_+", pos="above right", size="footnotesize")
    c.label((-m, -m), r"\tilde{\mathfrak{n}}_-", pos="below left", size="footnotesize")
