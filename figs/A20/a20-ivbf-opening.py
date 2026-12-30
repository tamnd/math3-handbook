"""A20, Chapter 3, fig:ivbf-opening. The degrees (k_1, k_2) of g(A) for A = (2, -2; -2, 2) with |k_1|, |k_2| <= 3.
The program computes the dimension of each degree by the method of Section 2.8 (exact fractions), and the value
(beta | beta) = sum k_i k_j a_ij / eps_i with eps = (1, 1) (eq:ivbf-roots). Checked: the positive roots in the box are the
nine degrees with |k_1 - k_2| <= 1, each of dimension 1; (beta | beta) is 2 when k_1 != k_2 and 0 when k_1 = k_2."""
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


A = ((2, -2), (-2, 2))
EPS = (Fraction(1), Fraction(1))
TOP = 3
DIMS = degrees(A, 2 * TOP)


def norm(b):
    return sum(Fraction(b[i] * b[j] * A[i][j]) / EPS[i] for i in range(2) for j in range(2))


POS = sorted(b for b in DIMS if DIMS[b] and max(b) <= TOP)
assert POS == sorted((p, q) for p in range(TOP + 1) for q in range(TOP + 1) if (p, q) != (0, 0) and abs(p - q) <= 1)
assert all(DIMS[b] == 1 for b in POS)
assert all(norm(b) == (0 if b[0] == b[1] else 2) for b in POS)

ALT = ("Two axes k1 and k2, with points whose coordinates run from -3 to 3. Filled dots mark the roots: the points (1, 0), (0, 1), "
       "(1, 1), (2, 1), (1, 2), (2, 2), (3, 2), (2, 3), (3, 3) and their negatives, in a band along the diagonal. A thin "
       "segment through the origin joins each root to its negative. A small square at the origin stands for h. Next "
       "to each positive root is its value of (beta | beta): 0 for the three points on the diagonal and 2 for the six "
       "points next to it.")


@figure("a20-ivbf-opening", size=(FULL, 3.0), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = TOP + 0.45
    c.view(-m - 0.3, m + 0.3, -m - 0.3, m + 0.3)
    c.segment((-m, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -m), (0, m), color="muted", width=0.5)
    c.label((m, 0), "k_1", pos="right", size="footnotesize")
    c.label((0, m), "k_2", pos="above", size="footnotesize")
    for b in POS:
        c.segment(b, (-b[0], -b[1]), color="accent", width=0.4)
    for b in POS:
        c.point(b, r=2.4)
        c.point((-b[0], -b[1]), r=2.4)
        side = "below right" if b[0] >= b[1] else "above left"
        c.label(b, str(norm(b)), pos=side, size="scriptsize")
    s = 0.25
    c.polygon([(-s, -s), (s, -s), (s, s), (-s, s)], fill="white", width=0.8)
    c.label((s, -s), r"\mathfrak{h}", pos="below right", size="footnotesize")
