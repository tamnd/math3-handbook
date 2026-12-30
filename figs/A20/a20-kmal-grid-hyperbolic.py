"""A20, Chapter 2, fig:kmal-grid-hyperbolic. The positive degrees (p, q) of height at most 8 for the hyperbolic
matrix (2, -3; -3, 2), with the multiplicity of each root. The program computes the dimension of each degree of g(A)
by the method of Section 2.8 (exact fractions) and the dimension of the free Lie algebra by Witt's formula. A ring is
a root, with its multiplicity in it; a small open dot is a degree of dimension 0 in which the free Lie
algebra is not zero. Checked: the multiplicities of the table of Section 2.8, the symmetry mult(p, q) = mult(q, p), and
that the roots other than the simple roots lie in the sector p/3 <= q <= 3p."""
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


A = ((2, -3), (-3, 2))
H = 8
DIMS = degrees(A, H)
TABLE = {(1, 1): 1, (1, 2): 1, (1, 3): 1, (2, 2): 1, (2, 3): 2, (2, 4): 1, (2, 5): 1, (3, 3): 3, (3, 4): 4,
         (3, 5): 4, (4, 4): 6}
ROOTS = sorted(b for b in DIMS if DIMS[b])
EMPTY = sorted(b for b in DIMS if not DIMS[b] and free_dim(*b))
assert {b: DIMS[b] for b in ROOTS if b[0] <= b[1] and min(b) >= 1} == TABLE
assert all(DIMS[(p, q)] == DIMS[(q, p)] for p, q in DIMS)
assert all(b[0] <= 3 * b[1] and b[1] <= 3 * b[0] for b in ROOTS if sum(b) > 1)
assert (1, 4) in EMPTY and (4, 1) in EMPTY

ALT = ("A triangular grid of the points (p, q) with p, q at least 0 and p + q at most 8. Two dashed lines from the "
       "origin, q = 3p and q = p/3, bound a sector. Small rings with numbers in them mark the roots: the simple roots (1, 0) "
       "and (0, 1) with 1, and inside the sector (1, 1), (1, 2), (1, 3), (2, 2) with 1, (2, 3) with 2, (2, 4) and "
       "(2, 5) with 1, (3, 3) with 3, (3, 4) and (3, 5) with 4, (4, 4) with 6, and the mirror images. Small open "
       "dots mark the other degrees away from the axes.")


@figure("a20-kmal-grid-hyperbolic", size=(FULL, 3.2), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = H + 0.5
    c.view(-0.9, m + 0.4, -0.9, m + 0.4)
    c.segment((-0.3, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -0.3), (0, m), color="muted", width=0.5)
    c.label((m, 0), "p", pos="right", size="footnotesize")
    c.label((0, m), "q", pos="above", size="footnotesize")
    for k in range(2, H + 1, 2):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.5)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.5)
    c.segment((0, 0), (H / 4 + 0.3, 3 * H / 4 + 0.9), color="accent", width=0.5, dash="dashed")
    c.segment((0, 0), (3 * H / 4 + 0.9, H / 4 + 0.3), color="accent", width=0.5, dash="dashed")
    for b in EMPTY:
        c.point(b, r=1.0, hollow=True, color="muted")
    for b in ROOTS:
        c.point(b, r=5.2, hollow=True)                    # a white disc over the lines, with the number in it
        c.label(b, str(DIMS[b]), pos="center", size="scriptsize")
