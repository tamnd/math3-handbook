"""C9, Chapter 9, fig:zkpf-schwartz-zippel. The zeros of two polynomials of degree 2 in two variables over F_13.

The left panel marks the zeros of f = (X - Y)(X + Y - 1), the union of two lines; the right panel marks the zeros of
f = X^2 + Y^2 - 1, a circle over F_13. The lemma of Schwartz and Zippel says that a nonzero polynomial of total degree
d has at most d |S|^(m - 1) zeros in S^m, here 2 * 13 = 26 of the 169 points. The program asserts the counts 25 and 12
and the bound, and that the two lines meet in exactly one point.
"""

from mhb.figlib import figure, style

N = 13


def zeros(f):
    return [(x, y) for x in range(N) for y in range(N) if f(x, y) % N == 0]


Z1 = zeros(lambda x, y: (x - y) * (x + y - 1))
Z2 = zeros(lambda x, y: x * x + y * y - 1)
assert len(Z1) == 25 and len(Z2) == 12
assert len(Z1) <= 2 * N and len(Z2) <= 2 * N
assert [(x, y) for (x, y) in Z1 if (x - y) % N == 0 and (x + y - 1) % N == 0] == [(7, 7)]

ALT = ("Two grids of 13 by 13 points. Left: 25 marked points, the zeros of (X - Y)(X + Y - 1), lying on two lines, the "
       "diagonal and a line that wraps around. Right: 12 marked points, the zeros of X squared plus Y squared minus "
       "1.")


@figure("c9-zkpf-schwartz-zippel", size=(5.3, 2.5), panels=2, aspect="equal", alt=ALT)
def sz(a, b):
    for c, z, title in ((a, Z1, r"(X - Y)(X + Y - 1)\text{: 25 zeros}"), (b, Z2, r"X^2 + Y^2 - 1\text{: 12 zeros}")):
        c.view(-2.0, 13.0, -2.4, 13.6)
        for x in range(N):
            for y in range(N):
                if (x, y) not in z:
                    c.point((x, y), r=0.5, color="muted")
        for p in z:
            c.point(p, r=1.7, color="accent")
        c.segment((-0.6, -0.6), (12.6, -0.6), width=style.AXIS)
        c.segment((-0.6, -0.6), (-0.6, 12.6), width=style.AXIS)
        for t in (0, 6, 12):
            c.label((t, -0.6), str(t), pos="below", size="scriptsize", gap=2)
            c.label((-0.6, t), str(t), pos="left", size="scriptsize", gap=2)
        c.label((6, 13.2), title, pos="above", size="footnotesize", gap=1)
