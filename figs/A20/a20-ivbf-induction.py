"""A20, Chapter 3, fig:ivbf-induction. The spaces g_j = sum of g_beta with ht beta = j, for A = (2, -3; -3, 2) and
|j| <= 4. The program computes dim g_beta by the method of Section 2.8 (exact fractions) and adds them by height;
dim g_{-j} = dim g_j, and g_0 = h has dimension 2 since det A = -5. Checked: the dimensions for j = 0, 1, 2, 3, 4 are
2, 2, 1, 2, 3. The arcs below the axis join g_j and g_{-j}; the arrows above the bars go from g_3 to g_2 and g_1, the
lower degrees where the step of the proof of thm:ivbf-form takes its values."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402
from math import cos, pi, sin  # noqa: E402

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
TOP = 4
DIMS = degrees(A, TOP)
DET = A[0][0] * A[1][1] - A[0][1] * A[1][0]
H = {0: 2 if DET != 0 else 3}                      # dim h = 2n - rank A
for j in range(1, TOP + 1):
    H[j] = H[-j] = sum(m for b, m in DIMS.items() if sum(b) == j)
assert DET == -5 and [H[j] for j in range(TOP + 1)] == [2, 2, 1, 2, 3]

W = 0.32
ALT = ("A bar chart over the integers j from -4 to 4. The bar heights are 3, 2, 1, 2, 2, 2, 1, 2, 3, symmetric about "
       "j = 0, and the middle bar is labelled h. Below the axis, grey arcs join the bars at j = 1 and -1 and "
       "at j = 2 and -2, and a dark arc joins j = 3 and -3. Above the bars, two arrows go from the bar at "
       "j = 3 to the bars at j = 2 and j = 1.")


@figure("a20-ivbf-induction", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-TOP - 0.8, TOP + 0.8, -3.6, 4.6)
    c.segment((-TOP - 0.6, 0), (TOP + 0.6, 0), color="ink", width=0.6)
    for j in range(-TOP, TOP + 1):
        h = H[j]
        c.region([(j - W, 0), (j + W, 0), (j + W, h), (j - W, h)], color="accent", k=0.75 if abs(j) == 3 else 0.88)
        c.polygon([(j - W, 0), (j + W, 0), (j + W, h), (j - W, h)], width=0.5)
        c.label((j, 0), str(j), pos="below", size="scriptsize")
    c.label((0, H[0]), r"\mathfrak{h}", pos="above", size="footnotesize")
    for j in (1, 2, 3):
        depth = 0.7 + 0.75 * j                       # half ellipse from -j to j below the axis
        pts = [(j * cos(pi * (1 + k / 60)), 0.45 * depth * sin(pi * (1 + k / 60)) - 0.45) for k in range(61)]
        c.curve(pts, color="ink" if j == 3 else "muted", width=0.9 if j == 3 else 0.6)
    for k in (2, 1):
        c.arrow((3, H[3] + 0.25), (k, H[k] + 0.25), color="ink", width=0.6)
    c.label((3, H[3] + 0.25), r"\mathfrak{g}_3", pos="above right", size="footnotesize")
