"""A15, Chapter 6, fig:frbg-isometry. Two class functions of D_5 that are 0 outside the rotations other than 1, induced to A_5."""

from itertools import permutations

from mhb.figlib import FULL, figure

S5 = 5 ** 0.5
PHI = (1 + S5) / 2


def mul(a, b):
    return tuple(a[b[x]] for x in range(5))


def inv(a):
    return tuple(a.index(x) for x in range(5))


G = [a for a in permutations(range(5)) if sum(a[i] > a[j] for i in range(5) for j in range(i, 5)) % 2 == 0]
R = (1, 2, 3, 4, 0)
A = [tuple(range(5))]
while len(A) < 5:
    A.append(mul(R, A[-1]))
L = [g for g in G if mul(mul(g, R), inv(g)) in A]
assert len(G) == 60 and len(L) == 10
ALPHA = {A[1]: S5, A[4]: S5, A[2]: -S5, A[3]: -S5}
BETA = {A[1]: 3 - PHI, A[4]: 3 - PHI, A[2]: 2 + PHI, A[3]: 2 + PHI}
KINDS = [A[0], R, A[2], (1, 0, 3, 2, 4), (1, 2, 0, 3, 4)]
CLASS = [{mul(mul(g, k), inv(g)) for g in G} for k in KINDS]
assert [len(k) for k in CLASS] == [1, 12, 12, 15, 20]


def induced(f):
    return [sum(f.get(mul(mul(inv(x), k), x), 0) for x in G) / 10 for k in KINDS]


for f in (ALPHA, BETA):
    assert all(abs(a - b) < 1e-9 for a, b in zip(induced(f), [0, f[A[1]], f[A[2]], 0, 0]))
    norm = sum(v * v for v in f.values()) / 10
    assert abs(sum(len(k) * v * v for k, v in zip(CLASS, induced(f))) / 60 - norm) < 1e-9 and round(norm) == (2 if f is ALPHA else 3)
ALT = ("Four diagrams with bars, two on the left for D_5 with four classes and two on the right for A_5 with five classes. In the upper row there is a bar up to the square root "
       "of 5 at the class of r and a bar down to minus the square root of 5 at the class of r squared. In the lower row both bars go up, a short one at r and a longer one at r squared. "
       "The bars on the right have the same heights as on the left. At all other classes there is a point at 0.")


@figure("a15-frbg-isometry", size=(FULL, 3.5), alt=ALT)
def isometry(c):
    u = 0.45
    for row, (f, sym) in enumerate(((ALPHA, r"\alpha"), (BETA, r"\beta"))):
        y0 = -row * 3.75
        val = (r"\sqrt5", r"-\sqrt5") if row == 0 else (r"3 - \varphi", r"2 + \varphi")
        for x0, names, sizes, title in ((0, ("1", "r", "r^2", "s"), (1, 2, 2, 5), sym),
                                        (5.6, ("1", "r", r"r^2", r"(1\ 2)(3\ 4)", r"(1\ 2\ 3)"), (1, 12, 12, 15, 20), r"\operatorname{Ind}" + sym)):
            n = len(names)
            c.segment((x0 - 0.4, y0), (x0 + n - 0.55, y0), color="muted", width=0.7)
            c.label((x0 - 0.5, y0), title, pos="left", size="small")
            for k in range(n):
                v = {1: f[A[1]], 2: f[A[2]]}.get(k, 0) * u
                if v:
                    c.path([(x0 + k - 0.22, y0), (x0 + k + 0.22, y0), (x0 + k + 0.22, y0 + v), (x0 + k - 0.22, y0 + v)], closed=True, color="accent",
                           width=0.6, fill="accent")
                    c.label((x0 + k, y0 + v), val[k - 1], pos="above" if v > 0 else "below", size="scriptsize")
                else:
                    c.point((x0 + k, y0), r=1.8)
                if row == 1:
                    c.label((x0 + k, y0 - 0.35), names[k], pos="center", size="scriptsize")
                    c.label((x0 + k, y0 - 0.8), str(sizes[k]), pos="center", size="scriptsize", color="muted")
