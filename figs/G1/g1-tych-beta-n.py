"""G1, Chapter 9, fig:tych-beta-n. The space of ultrafilters on N.

The principal ultrafilters iota(0), ..., iota(7) are dots on a line, with dots after them; each is isolated. The free
ultrafilters form the closed set at the right, drawn as a rounded box. Each free ultrafilter contains exactly one of
the even numbers A and the odd numbers, so the box splits into two parts. The basic open set A-hat is shaded: small
discs about iota(n) for even n, and the upper part of the box. The program checks on the principal ultrafilters,
modelled as the sets of the subsets of {0, ..., 7} that contain n, that iota(n) is in A-hat exactly when n is even,
and that each of them contains exactly one of A and its complement.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

N = 8
U = range(N)
A = frozenset(n for n in U if n % 2 == 0)
SUBSETS = [frozenset(s) for k in range(N + 1) for s in combinations(U, k)]


def principal(n):
    return {s for s in SUBSETS if n in s}


for n in U:
    P = principal(n)
    assert (A in P) == (n % 2 == 0)
    assert (A in P) != (frozenset(U) - A in P)
ALT = ("A row of eight dots labelled 0 to 7, the principal ultrafilters, followed by three small dots. To the right "
       "is a rounded box for the free ultrafilters, split by a line into an upper and a lower part. The even dots 0, "
       "2, 4 and 6 sit in small shaded discs, and the upper part of the box is shaded too; together these make the "
       "set A hat for the even numbers A.")
BOX = (9.6, -0.9, 12.4, 0.9)


@figure("g1-tych-beta-n", size=(FULL * 0.9, 1.5), alt=ALT)
def beta_n(c):
    c.view(-0.6, 12.9, -1.35, 1.25)
    for n in U:
        if n % 2 == 0:
            c.circle((n, 0), 0.38, color="accent", width=0.6)
            c.region([(n - 0.27, -0.27), (n + 0.27, -0.27), (n + 0.27, 0.27), (n - 0.27, 0.27)], color="accent",
                     k=0.75)
        c.point((n, 0), r=1.4)
        c.label((n, 0), r"\iota(%d)" % n if n < 2 else str(n), pos="below", size="scriptsize", gap=18)
    for x in (8.1, 8.4, 8.7):
        c.point((x, 0), r=0.7, color="muted")
    x0, y0, x1, y1 = BOX
    c.region([(x0 + 0.05, 0), (x1 - 0.05, 0), (x1 - 0.05, y1 - 0.05), (x0 + 0.05, y1 - 0.05)], color="accent", k=0.75)
    c.rounded_rect(x0, y0, x1, y1, r=0.2, color="ink", width=0.7)
    c.segment((x0, 0), (x1, 0), color="ink", width=0.5, dash="dashed")
    c.label(((x0 + x1) / 2, 0.45), r"\text{contain } A", pos="center", size="scriptsize")
    c.label(((x0 + x1) / 2, -0.45), r"\text{contain } \mathbb{N} \setminus A", pos="center", size="scriptsize")
    c.text(((x0 + x1) / 2, y0), "free ultrafilters", pos="below", size="scriptsize")
