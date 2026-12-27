"""F2, Chapter 7, fig:henk-quotient. The term model of {f^4(c) = f(c)}. Left: the closed terms c, f(c), ..., f^7(c)
on a line, each joined to the next by f, with the equations f^(n+4)(c) = f^(n+1)(c) as arcs. Right: the four classes
[c], [f(c)], [f^2(c)], [f^3(c)] with f as arrows; [c] leads into a cycle of length 3.

The program computes the classes of f^0(c), ..., f^7(c) with a small union-find (join f^4(c) to f(c), then close
under f) and checks the four classes and the map f on them.
"""

from mhb.figlib import FULL, figure

N = 8
parent = list(range(N))


def find(i):
    while parent[i] != i:
        i = parent[i]
    return i


def union(i, j):
    a, b = find(i), find(j)
    if a != b:
        parent[max(a, b)] = min(a, b)
        return True
    return False


union(4, 1)
changed = True
while changed:
    changed = False
    for i in range(N - 1):
        for j in range(N - 1):
            if find(i) == find(j) and union(i + 1, j + 1):
                changed = True
CLASSES = {}
for i in range(N):
    CLASSES.setdefault(find(i), []).append(i)
assert sorted(CLASSES.values()) == [[0], [1, 4, 7], [2, 5], [3, 6]]
FMAP = {find(i): find(i + 1) for i in range(N - 1)}
assert FMAP == {0: 1, 1: 2, 2: 3, 3: 1}


def term(n):
    return {0: "c", 1: "f(c)"}.get(n, rf"f^{{{n}}}(c)")


ALT = ("Left: eight dots on a line, labelled c, f of c, f squared of c, up to f to the seventh of c, with an arrow f "
       "from each dot to the next. Dashed lines in colour join f to the fourth of c with f of c, f to the fifth of c "
       "with f squared of c, f to the sixth of c with f cubed of c, and f to the seventh of c with f to the fourth "
       "of c. Right: four classes. The class of c has an arrow f to the class of f of c, which has an arrow to the "
       "class of f squared of c, then to the class of f cubed of c, and from there back to the class of f of c.")

H_IN = 1.5


@figure("f2-henk-quotient", size=(FULL, H_IN), alt=ALT)
def quotient(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y = 0.45, 1.0, 1.2
    xs = [x0 + n * dx for n in range(N)]
    for n, x in enumerate(xs):
        c.point((x, y))
        c.label((x, y - 0.12), term(n), pos="below", size="footnotesize")
        if n + 1 < N:
            c.arrow((x + 0.12, y), (x + dx - 0.12, y), color="ink", width=0.5)
    c.label((x0 + dx / 2, y), "f", pos="above", size="footnotesize")
    for n in range(1, N - 3):
        a, b = xs[n] + 0.06, xs[n + 3] - 0.06
        h = 0.55 + 0.32 * (n - 1)
        pts = [(a, y + 0.12), (a, y + h), (b, y + h), (b, y + 0.12)]
        c.path(pts, color="accent", width=0.5, dash="dashed")
    c.text(((xs[1] + xs[4]) / 2, H - 0.12), "equations", size="footnotesize", color="accent")
    c.segment((8.35, 0.15), (8.35, H - 0.15), color="light", width=0.5)
    pos = {0: (9.0, 1.75), 1: (10.7, 1.75), 2: (12.4, 2.85), 3: (12.4, 0.65)}
    half = {0: 0.4, 1: 0.62, 2: 0.65, 3: 0.65}
    for k, p in pos.items():
        r = half[k]
        c.rounded_rect(p[0] - r, p[1] - 0.3, p[0] + r, p[1] + 0.3, 0.12, color="accent", width=0.5)
        c.label(p, rf"[{term(k)}]", pos="center", size="footnotesize")
    c.arrow((9.45, 1.75), (10.03, 1.75), color="ink", width=0.5, label="f", pos="above", at=0.5)
    c.arrow((11.2, 2.1), (11.75, 2.6), color="ink", width=0.5)
    c.arrow((12.4, 2.5), (12.4, 1.0), color="ink", width=0.5)
    c.arrow((11.75, 0.9), (11.2, 1.4), color="ink", width=0.5)
