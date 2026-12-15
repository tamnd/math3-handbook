"""T1, Chapter 1, fig:zn-linear. The map x -> 6x modulo 10.

The top row holds x = 0, ..., 9, the bottom row the residues 0, ..., 9, and an arrow goes from x to 6x mod 10. Only
the even residues are reached, each by two values of x, since gcd(6, 10) = 2. The two arrows into 4, from x = 4 and
x = 9, are blue: the congruence 6x = 4 (mod 10) has these two solutions. The odd residues are hollow: 6x = 5 has
none. The program checks the image and the solutions.
"""

from mhb.figlib import FULL, figure

N, A, B = 10, 6, 4
IMG = {x: A * x % N for x in range(N)}
assert sorted(set(IMG.values())) == [0, 2, 4, 6, 8]
SOL = [x for x in range(N) if IMG[x] == B]
assert SOL == [4, 9]

ALT = ("Two rows of ten dots labelled 0 to 9. An arrow goes from each top dot x to the bottom dot 6x mod 10. The "
       "bottom dots 0, 2, 4, 6 and 8 each receive two arrows; the odd ones receive none and are hollow. The arrows "
       "from 4 and from 9 to 4 are blue.")


@figure("t1-zn-linear", size=(FULL, 1.6), alt=ALT)
def linear(c):
    dx, top, bot = 1.0, 1.6, 0.0
    c.text((-0.9, top), r"$x$", pos="center")
    c.text((-0.9, bot), r"$6x \bmod 10$", pos="center")
    for x in range(N):
        col = "series1" if x in SOL else "muted"
        c.arrow((x * dx, top - 0.12), (IMG[x] * dx, bot + 0.14), color=col, width=0.9 if x in SOL else 0.5)
    for k in range(N):
        c.point((k * dx, top), color="series1" if k in SOL else "ink")
        c.label((k * dx, top), str(k), pos="above", size="footnotesize")
        hit = k in IMG.values()
        c.point((k * dx, bot), color="series1" if k == B else "ink", hollow=not hit)
        c.label((k * dx, bot), str(k), pos="below", size="footnotesize")
