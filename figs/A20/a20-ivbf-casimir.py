"""A20, Chapter 3, fig:ivbf-casimir. The positive roots gamma = x alpha_1 + y alpha_2 of height at most 6 of g(A) for
A = (2, -3; -3, 2), computed by the method of Section 2.8 (exact fractions), with an arrow from gamma to gamma + alpha_1
when both are roots of height at most 6. Checked: there are 13 roots, 8 arrows, and the roots without an incoming arrow
are alpha_1, alpha_2, alpha_1 + 2 alpha_2, alpha_1 + 3 alpha_2 and 2 alpha_1 + 4 alpha_2."""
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
HMAX = 6
DIMS = degrees(A, HMAX)
ROOTS = sorted(b for b, m in DIMS.items() if m)
ARROWS = [(g, (g[0] + 1, g[1])) for g in ROOTS if (g[0] + 1, g[1]) in ROOTS]
SOURCES = sorted(g for g in ROOTS if (g[0] - 1, g[1]) not in ROOTS)
assert len(ROOTS) == 13 and len(ARROWS) == 8
assert SOURCES == [(0, 1), (1, 0), (1, 2), (1, 3), (2, 4)]

ALT = ("Points in the first quadrant with coordinates x and y from 0 to 4: the positive roots (1, 0), (0, 1), (1, 1), "
       "(2, 1), (1, 2), (3, 1), (2, 2), (1, 3), (3, 2), (2, 3), (4, 2), (3, 3), (2, 4). Horizontal arrows go one step "
       "to the right, from (0, 1) to (1, 1), (1, 1) to (2, 1), (2, 1) to (3, 1), (1, 2) to (2, 2), (2, 2) to (3, 2), "
       "(3, 2) to (4, 2), (1, 3) to (2, 3), and (2, 3) to (3, 3). The point (1, 0), the root alpha_1, is a square.")


@figure("a20-ivbf-casimir", size=(FULL * 0.75, 2.6), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-0.6, 4.8, -0.6, 4.6)
    c.segment((-0.4, 0), (4.6, 0), color="muted", width=0.5)
    c.segment((0, -0.4), (0, 4.4), color="muted", width=0.5)
    c.label((4.6, 0), "x", pos="right", size="footnotesize")
    c.label((0, 4.4), "y", pos="above", size="footnotesize")
    for g, h in ARROWS:
        c.arrow((g[0] + 0.12, g[1]), (h[0] - 0.14, h[1]), color="accent", width=0.8)
    for g in ROOTS:
        if g == (1, 0):
            s = 0.07
            c.polygon([(1 - s, -s), (1 + s, -s), (1 + s, s), (1 - s, s)], fill="ink", width=0.5)
        else:
            c.point(g, r=2.3)
    c.label((1, 0), r"\alpha_1", pos="below", size="scriptsize", gap=5)
    c.label((0, 1), r"\alpha_2", pos="left", size="scriptsize")
