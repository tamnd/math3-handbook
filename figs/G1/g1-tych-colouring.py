"""G1, Chapter 9, fig:tych-colouring. A 3-colouring of an infinite strip of triangles.

The vertices are a_n = (n, 1) and b_n = (n + 1/2, 0) for n = 0, 1, 2, ..., and the edges are a_n a_{n+1},
b_n b_{n+1}, a_n b_n and b_n a_{n+1}, so the strip is a row of triangles. Nine columns are drawn, with dots to the
right. The colouring c(a_n) = n mod 3, c(b_n) = (n + 2) mod 3 is drawn as a filled dot in the accent colour (0), a
black dot (1) and a hollow dot (2). The dashed box is a finite set F, the vertices with n = 3, 4, 5. The program
checks that the colouring is proper on each drawn edge and that F holds six vertices.
"""

from mhb.figlib import FULL, figure

N = 9
A = {n: (float(n), 1.0) for n in range(N)}
B = {n: (n + 0.5, 0.0) for n in range(N)}
COL = {("a", n): n % 3 for n in range(N)} | {("b", n): (n + 2) % 3 for n in range(N)}
EDGES = ([(("a", n), ("a", n + 1)) for n in range(N - 1)] + [(("b", n), ("b", n + 1)) for n in range(N - 1)]
         + [(("a", n), ("b", n)) for n in range(N)] + [(("b", n), ("a", n + 1)) for n in range(N - 1)])
assert all(COL[u] != COL[v] for u, v in EDGES)
F = [(s, n) for s in "ab" for n in (3, 4, 5)]
assert len(F) == 6
ALT = ("A long horizontal strip of triangles between two rows of dots, with three dots at the right to show that it "
       "goes on. The dots come in three kinds, coloured, black and hollow, and no edge joins two dots of the same "
       "kind. A dashed box around the middle holds six of the dots.")


def xy(v):
    s, n = v
    return A[n] if s == "a" else B[n]


@figure("g1-tych-colouring", size=(FULL * 0.95, 1.4), alt=ALT)
def colouring(c):
    c.view(-0.4, 10.2, -0.35, 1.35)
    for u, v in EDGES:
        c.segment(xy(u), xy(v), color="muted", width=0.6)
    for v, k in COL.items():
        if k == 0:
            c.point(xy(v), r=2.0, color="accent")
        elif k == 1:
            c.point(xy(v), r=2.0, color="ink")
        else:
            c.point(xy(v), r=2.0, color="ink", hollow=True)
    for x in (9.4, 9.6, 9.8):
        c.point((x, 0.5), r=0.7, color="muted")
    c.rounded_rect(2.75, -0.22, 5.75, 1.22, r=0.12, color="ink", width=0.6, dash="dashed")
    c.label((5.75, 1.22), "F", pos="above right", size="scriptsize", gap=1)
