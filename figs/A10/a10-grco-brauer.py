"""A10, Chapter 6, fig:grco-brauer. The crossed product with the trivial cocycle for C_3, as matrices over L.

An entry is a pair (letter, i) for sigma^i of the letter. The matrix of x has sigma^i(x) at the place (i, i), and the
matrix of u_sigma has 1 at (i, i+1). The program checks u x = sigma(x) u and u^3 = 1, and that the three broken
diagonals fill the matrix.
"""

from mhb.figlib import FULL, figure

n = 3
D = lambda x, k=0: {(i, i): (x, (i + k) % n) for i in range(n)}                    # the matrix of sigma^k(x)
U = lambda k: {(i, (i + k) % n) for i in range(n)}                                 # the places of the 1s of u^k
left = lambda u, d: {(i, j): d[j, j] for i, j in u}                                # u times a diagonal matrix
right = lambda d, u: {(i, j): d[i, i] for i, j in u}                               # a diagonal matrix times u
compose = lambda u, v: {(i, k) for i, j in u for jj, k in v if j == jj}
assert left(U(1), D("x")) == right(D("x", 1), U(1))
assert compose(U(1), U(1)) == U(2) and compose(U(2), U(1)) == U(0)
assert U(0) | U(1) | U(2) == {(i, j) for i in range(n) for j in range(n)}

ALT = ("Four matrices with three rows and columns. The first one, for x, has x, sigma x and sigma squared x on the "
       "diagonal. The second one, for u sigma, has 1 at the places right of the diagonal and in the lower left corner. "
       "The third one, for x u sigma, has x, sigma x and sigma squared x at these places. The last one, for x plus y u "
       "sigma plus z u sigma squared, is full: each of the letters x, y, z has its own tint and fills one broken "
       "diagonal.")

S = 0.92
NAME = lambda e: ["{}", r"\sigma({})", r"\sigma^2({})"][e[1]].format(e[0])


@figure("a10-grco-brauer", size=(FULL, 1.75), alt=ALT)
def brauer(c):
    full = {**right(D("x"), U(0)), **right(D("y"), U(1)), **right(D("z"), U(2))}
    panels = [(D("x"), "x"), ({p: ("1", 0) for p in U(1)}, r"u_\sigma"), (right(D("x"), U(1)), r"xu_\sigma"),
              (full, r"x + yu_\sigma + zu_{\sigma^2}")]
    for k, (m, name) in enumerate(panels):
        ox = k * (n * S + 0.55)
        for i in range(n):
            for j in range(n):
                x, y = ox + j * S, (n - 1 - i) * S
                box = [(x, y), (x + S, y), (x + S, y + S), (x, y + S)]
                e = m.get((i, j))
                if e:
                    tone = {"x": 0.68, "y": 0.84, "z": 0.94, "1": 0.84}[e[0]] if k == 3 else 0.8
                    c.region(box, k=tone)
                    c.label((x + S / 2, y + S / 2), NAME(e), pos="center", size="footnotesize")
        for i in range(n + 1):
            c.segment((ox + i * S, 0), (ox + i * S, n * S), color="muted", width=0.5)
            c.segment((ox, i * S), (ox + n * S, i * S), color="muted", width=0.5)
        c.label((ox + n * S / 2, -0.4), name, pos="center")
