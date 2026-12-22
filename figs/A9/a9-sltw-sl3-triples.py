"""A9, Chapter 2, fig:sltw-sl3-triples. The adjoint module of sl_3 under two sl2-triples."""

from mhb.figlib import FULL, figure


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def bracket(a, b):
    p, q = mul(a, b), mul(b, a)
    return [[p[i][j] - q[i][j] for j in range(3)] for i in range(3)]


def mat(**kw):
    m = [[0] * 3 for _ in range(3)]
    for key, v in kw.items():
        m[int(key[1]) - 1][int(key[2]) - 1] = v
    return m


def diag(a, b, c):
    return mat(E11=a, E22=b, E33=c)


ZERO = diag(0, 0, 0)
# For each triple (x, t, y): the primitive vectors with their weights.
CASES = [
    ((mat(E12=1), diag(1, -1, 0), mat(E21=1)),
     [(mat(E12=1), 2, "E_{12}"), (mat(E13=1), 1, "E_{13}"), (mat(E32=1), 1, "E_{32}"), (diag(1, 1, -2), 0, "z")]),
    ((mat(E12=1, E23=1), diag(2, 0, -2), mat(E21=2, E32=2)),
     [(mat(E13=1), 4, "E_{13}"), (mat(E12=1, E23=1), 2, "x'")]),
]
for (x, t, y), prims in CASES:
    assert bracket(x, y) == t and bracket(t, x) == [[2 * v for v in r] for r in x]
    dim = 0
    for v, w, _ in prims:
        assert bracket(x, v) == ZERO and bracket(t, v) == [[w * a for a in r] for r in v]
        u, n = v, 0
        while u != ZERO:            # the length of the string of v
            u, n = bracket(y, u), n + 1
        assert n == w + 1
        dim += n
    assert dim == 8

DX, DY = 0.5, 0.62
ALT = ("Two panels with rows of dots over the weights. Panel (a), for the triple of E_12, has rows V(2), V(1), V(1), V(0) "
       "that start at E_12, E_13, E_32 and z = diag(1, 1, -2). Panel (b), for the principal triple, has rows V(4) and "
       "V(2) that start at E_13 and x'.")


@figure("a9-sltw-sl3-triples", size=(FULL, 2.0), panels=2, alt=ALT)
def triples(left, right):
    for c, (_, prims) in ((left, CASES[0]), (right, CASES[1])):
        top = 0.45 + 3 * DY if c is left else 0.45 + 2 * DY
        for w in range(-4, 5):
            c.label((w * DX, -0.22), str(w), pos="center", size="footnotesize")
        c.segment((-4.4 * DX, 0.04), (4.4 * DX, 0.04), color="muted", width=0.5)
        for r, (_, m, name) in enumerate(prims):
            y = top - r * DY
            if m:
                c.segment((-m * DX, y), (m * DX, y), color="accent", width=0.8)
            for w in range(-m, m + 1, 2):
                c.point((w * DX, y), color="ink", r=2.4)
            c.label((m * DX, y + 0.05), name, pos="above", size="scriptsize")
            c.label((-5.3 * DX, y), f"V({m})", pos="center", size="footnotesize")
