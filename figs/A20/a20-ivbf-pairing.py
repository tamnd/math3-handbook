"""A20, Chapter 3, fig:ivbf-pairing. The roots beta = x alpha_1 + y alpha_2 of height at most 6 of g(A) for
A = (2, -3; -3, 2), and their negatives. The program computes dim g_beta by the method of Section 2.8 (exact
fractions), and (beta | beta) = 2(x^2 - 3xy + y^2) for eps = (1, 1) (eq:ivbf-roots). Checked: there are 13 positive
roots; (beta | beta) > 0 exactly for (1, 0), (0, 1), (3, 1), (1, 3), each of dimension 1; the dimensions 2 occur at
(3, 2) and (2, 3), and 3 at (3, 3); no root has (beta | beta) = 0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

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


A = ((2, -3), (-3, 2))
EPS = (Fraction(1), Fraction(1))
HMAX = 6
DIMS = degrees(A, HMAX)
ROOTS = sorted(b for b, m in DIMS.items() if m)


def norm(b):
    return sum(Fraction(b[i] * b[j] * A[i][j]) / EPS[i] for i in range(2) for j in range(2))


REAL = [b for b in ROOTS if norm(b) > 0]
assert len(ROOTS) == 13 and sorted(REAL) == [(0, 1), (1, 0), (1, 3), (3, 1)]
assert all(DIMS[b] == 1 for b in REAL) and all(norm(b) != 0 for b in ROOTS)
assert {b: DIMS[b] for b in ROOTS if DIMS[b] > 1} == {(2, 3): 2, (3, 2): 2, (3, 3): 3}
assert all(norm(b) == 2 * (b[0] ** 2 - 3 * b[0] * b[1] + b[1] ** 2) for b in ROOTS)

ALT = ("Points in the plane with coordinates x and y from -4 to 4. The positive roots are (1, 0), (0, 1), (1, 1), "
       "(2, 1), (1, 2), (3, 1), (2, 2), (1, 3), (3, 2), (2, 3), (4, 2), (3, 3), (2, 4), and their negatives are drawn "
       "too. A thin segment through the origin joins each root to its negative. The points (1, 0), (0, 1), (3, 1), "
       "(1, 3) and their negatives are filled; all others are hollow. A number next to each positive root gives its "
       "dimension: 2 at (3, 2) and (2, 3), 3 at (3, 3), and 1 elsewhere.")


@figure("a20-ivbf-pairing", size=(FULL, 3.0), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = 4.5
    c.view(-m - 0.3, m + 0.3, -m - 0.3, m + 0.3)
    c.segment((-m, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -m), (0, m), color="muted", width=0.5)
    c.label((m, 0), "x", pos="right", size="footnotesize")
    c.label((0, m), "y", pos="above", size="footnotesize")
    for b in ROOTS:
        c.segment(b, (-b[0], -b[1]), color="accent", width=0.4)
    for b in ROOTS:
        hollow = norm(b) < 0
        c.point(b, r=2.3, hollow=hollow)
        c.point((-b[0], -b[1]), r=2.3, hollow=hollow)
        c.label(b, str(DIMS[b]), pos="above right", size="scriptsize")
    c.point((0, 0), r=1.2, color="muted")
