"""A4, Chapter 5, fig:pring-roots-z8. The values of x^2 - 1 on Z/8.

A bar over each a = 0, ..., 7 has the height of a^2 - 1 reduced modulo 8, from 0 to 7. The four roots 1, 3, 5 and 7
have height 0 and are marked. The program computes the values, checks that the roots are exactly the odd residues,
and checks the two factorizations (x - 1)(x - 7) and (x - 3)(x - 5) of x^2 - 1 in (Z/8)[x].
"""

from mhb.figlib import FULL, figure, tint

N = 8
VALUES = [(a * a - 1) % N for a in range(N)]
ROOTS = [a for a in range(N) if VALUES[a] == 0]
assert VALUES == [7, 0, 3, 0, 7, 0, 3, 0] and ROOTS == [1, 3, 5, 7]
for r, s in ((1, 7), (3, 5)):
    assert ((r + s) % N, (r * s) % N) == (0, N - 1)      # (x - r)(x - s) = x^2 - (r + s)x + rs = x^2 - 1

ALT = ("Bars over the eight residues 0 to 7 of Z/8, with heights 7, 0, 3, 0, 7, 0, 3, 0: the values of x^2 - 1 "
       "modulo 8. The residues 1, 3, 5 and 7 have no bar and carry a dot on the axis, marking the four roots.")


@figure("a4-pring-roots-z8", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def roots(c):
    c.axes(-0.6, 7.6, 0, 7.5, xlabel="a", ylabel="", xticks=list(range(N)), yticks=[0, 1, 3, 7],
           yticklabels=["", "1", "3", "7"], origin=(-0.6, 0))
    for a, v in enumerate(VALUES):
        if v:
            c.region([(a - 0.3, 0), (a + 0.3, 0), (a + 0.3, v), (a - 0.3, v)], color="accent", edge="accent",
                     width=0.5)
        else:
            c.point((a, 0), color="accent", r=2.6)
    c.label((7.6, 7.2), r"a^2 - 1 \bmod 8", pos="left", size="footnotesize")
