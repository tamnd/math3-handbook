"""A20, Chapter 2, fig:kmal-grid-affine. The positive degrees (p, q) of height at most 12 for the affine matrix
(2, -2; -2, 2). The program computes the dimension of each degree of g(A) by the method of Section 2.8 (exact
fractions) and the dimension of the free Lie algebra by Witt's formula. A filled dot is a root; a small open dot is a
degree of dimension 0 in which the free Lie algebra is not zero. Checked: every degree has dimension 1 when
|p - q| <= 1 and 0 otherwise, as Section 2.8 states."""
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


A = ((2, -2), (-2, 2))
H = 12
DIMS = degrees(A, H)
ROOTS = sorted(b for b in DIMS if DIMS[b])
EMPTY = sorted(b for b in DIMS if not DIMS[b] and free_dim(*b))
assert all(DIMS[b] == (1 if abs(b[0] - b[1]) <= 1 else 0) for b in DIMS)
assert len(DIMS) == sum(h + 1 for h in range(1, H + 1)) and len(ROOTS) == 6 + 2 * 6
assert all(min(b) >= 1 for b in EMPTY) and (1, 3) in EMPTY and (2, 0) not in EMPTY

ALT = ("A triangular grid of the points (p, q) with p, q at least 0 and p + q at most 12. Filled dots lie on three "
       "parallel diagonal lines, q = p, q = p + 1 and q = p - 1, from the simple roots (1, 0) and (0, 1) up to "
       "(6, 6), (5, 6) and (6, 5). Small open dots fill the rest of the triangle away from the axes. On the axes, "
       "only (1, 0) and (0, 1) carry dots.")


@figure("a20-kmal-grid-affine", size=(FULL, 3.2), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = H + 0.6
    c.view(-0.9, m + 0.4, -0.9, m + 0.4)
    c.segment((-0.3, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -0.3), (0, m), color="muted", width=0.5)
    c.label((m, 0), "p", pos="right", size="footnotesize")
    c.label((0, m), "q", pos="above", size="footnotesize")
    for k in range(2, H + 1, 2):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.5)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.5)
    for s in (-1, 0, 1):
        x0, x1 = max(0, -s) - 0.4, (H - s) / 2 + 0.4
        c.segment((x0, x0 + s), (x1, x1 + s), color="accent", width=0.5)
    for b in EMPTY:
        c.point(b, r=1.0, hollow=True, color="muted")
    for b in ROOTS:
        c.point(b, r=2.0)
