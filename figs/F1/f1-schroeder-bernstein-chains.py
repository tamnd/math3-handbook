"""F1, Chapter 10, fig:schroeder-bernstein-chains. The proof of the Schroeder-Bernstein theorem for f(n) = g(n) = n + 1.

The top row is A = N and the bottom row is B = N, both cut off at 9. (a) The arrows of f go from A down to B and the
arrows of g from B up to A. The chain that starts at C_0 = A minus g(B) = {0} is in the accent. (b) The bijection h:
f on C and the inverse of g off C. The method: the program computes the sets C_n by their recursion on a long stretch
of N, checks that C is the set of even numbers, computes h by its definition, and checks that h is a bijection of
{0, ..., 9} (it swaps 2k and 2k + 1) before it draws the arrows.
"""

from mhb.figlib import FULL, figure, style

BIG = 400
f = lambda n: n + 1          # noqa: E731
g = lambda n: n + 1          # noqa: E731
gB = {g(b) for b in range(BIG)}
Cn = {a for a in range(BIG) if a not in gB}
C = set(Cn)
for _ in range(BIG):
    Cn = {g(f(x)) for x in Cn if g(f(x)) < BIG}
    C |= Cn
assert {x for x in C if x < 100} == {x for x in range(100) if x % 2 == 0}


def h(x):
    return f(x) if x in C else x - 1          # g^{-1}(x) = x - 1, defined since x is in g(B)


N = 10
assert sorted(h(x) for x in range(N)) == list(range(N))

ALT = ("Two panels, each with a top row of dots A numbered 0 to 9 and a bottom row B numbered 0 to 9. In the first "
       "panel, arrows go from each top dot n down to bottom dot n + 1, and from each bottom dot n up to top dot "
       "n + 1; the zigzag that starts at top dot 0 is in colour. In the second panel the arrows go from top 0 to "
       "bottom 1, top 1 to bottom 0, top 2 to bottom 3, top 3 to bottom 2, and so on.")

S, Y = 0.42, 0.9


def rows(c):
    for n in range(N):
        hot = n in C
        c.point((n * S, Y), color="accent" if hot else "ink", r=1.6)
        c.label((n * S, Y), str(n), pos="above", color="accent" if hot else "ink", size="footnotesize")
        c.point((n * S, 0.0), r=1.6)
        c.label((n * S, 0.0), str(n), pos="below", size="footnotesize")
    c.label((-0.35, Y), "A", pos="left")
    c.label((-0.35, 0.0), "B", pos="left")


def arrow(c, p, q, color):
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    t = 0.1 / (dx * dx + dy * dy) ** 0.5
    c.arrow((x0 + t * dx, y0 + t * dy), (x1 - t * dx, y1 - t * dy), color=color, width=style.CTRL)


@figure("f1-schroeder-bernstein-chains", size=(FULL, 1.6), panels=2, alt=ALT)
def chains(a, b):
    rows(a)
    for n in range(N - 1):
        arrow(a, (n * S, Y), (f(n) * S, 0.0), "accent" if n in C else "muted")
        arrow(a, (n * S, 0.0), (g(n) * S, Y), "accent" if g(n) in C else "muted")
    a.caption = r"$f$ down, $g$ up"
    rows(b)
    for n in range(N):
        arrow(b, (n * S, Y), (h(n) * S, 0.0), "accent" if n in C else "ink")
    b.caption = r"the bijection $h$"
