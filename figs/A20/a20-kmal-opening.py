"""A20, Chapter 2, fig:kmal-opening. The first brackets of e_1 and e_2 at their degrees (k_1, k_2), for sl_3 and for
the affine matrix (2, -2; -2, 2). The program computes the dimension of every degree of height at most 6 by the method
of Section 2.8 (the images [e_j, x] of the brackets, reduced with exact fractions) and the dimension of the free Lie
algebra by Witt's formula. A dot is a degree of dimension 1; a cross is a degree of dimension 0 that an arrow reaches
and in which the free Lie algebra is not zero. Checked: for sl_3 the dots are (1, 0), (0, 1), (1, 1) and the crosses
(2, 1), (1, 2); for the affine matrix the dots are the degrees with |k_1 - k_2| <= 1 and the crosses (3, 1), (1, 3)."""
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


MATRICES = [((2, -1), (-1, 2)), ((2, -2), (-2, 2))]
TOP = 3
DIMS = [degrees(a, 2 * TOP) for a in MATRICES]


def panel_data(d):
    dots = sorted(b for b in d if d[b] and max(b) <= TOP)
    arrows, crosses = [], set()
    for b in dots:
        for t in ((b[0] + 1, b[1]), (b[0], b[1] + 1)):
            if max(t) > TOP or free_dim(*t) == 0:
                continue
            arrows.append((b, t))
            if not d.get(t, 0):
                crosses.add(t)
    return dots, arrows, sorted(crosses)


DATA = [panel_data(d) for d in DIMS]
assert DATA[0][0] == [(0, 1), (1, 0), (1, 1)] and DATA[0][2] == [(1, 2), (2, 1)]
assert all(DIMS[0][b] == 0 for b in DIMS[0] if sum(b) >= 3)
assert DATA[1][0] == sorted(b for b in DIMS[1] if max(b) <= TOP and abs(b[0] - b[1]) <= 1)
assert all(DIMS[1][b] == 1 for b in DATA[1][0]) and DATA[1][2] == [(1, 3), (3, 1)]

ALT = ("Two small grids of the points (k1, k2) with coordinates from 0 to 3. Arrows to the right are ad e1, arrows up "
       "are ad e2. In the first grid, for sl3, dots sit at (1, 0), (0, 1) and (1, 1), and arrows from (1, 1) end at "
       "crosses at (2, 1) and (1, 2). In the second grid, for the affine matrix, dots sit at all points with "
       "|k1 - k2| at most 1, along the diagonal up to (3, 3), and crosses sit at (3, 1) and (1, 3).")

G = 0.16


@figure("a20-kmal-opening", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def draw(*cs):
    for c, (dots, arrows, crosses), cap in zip(cs, DATA, [r"$\mathfrak{sl}_3$", r"$(2, -2; -2, 2)$"]):
        c.view(-0.6, TOP + 0.6, -0.6, TOP + 0.6)
        c.segment((-0.4, 0), (TOP + 0.4, 0), color="muted", width=0.5)
        c.segment((0, -0.4), (0, TOP + 0.4), color="muted", width=0.5)
        for k in range(1, TOP + 1):
            c.label((k, 0), str(k), pos="below", size="scriptsize", gap=4.0)
            c.label((0, k), str(k), pos="left", size="scriptsize", gap=4.0)
        c.label((TOP + 0.4, 0), "k_1", pos="right", size="footnotesize")
        c.label((0, TOP + 0.4), "k_2", pos="above", size="footnotesize")
        for p, q in arrows:
            dx, dy = q[0] - p[0], q[1] - p[1]
            c.arrow((p[0] + G * dx, p[1] + G * dy), (q[0] - G * dx, q[1] - G * dy), color="accent", width=0.8)
        for b in dots:
            c.point(b, r=2.4)
        for x, y in crosses:
            s = 0.11
            c.segment((x - s, y - s), (x + s, y + s), width=1.0)
            c.segment((x - s, y + s), (x + s, y - s), width=1.0)
        c.caption = cap
