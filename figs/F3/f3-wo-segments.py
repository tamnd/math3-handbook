"""F3, Chapter 3, fig:wo-segments. A well-order of type omega + 3 and the initial segment below one of its elements.

The elements are drawn as in fig:wo-opening. The element a is the second point after the copy of omega, and the
segment W_a is everything to its left: the copy of omega and one more point. The program checks the count.
"""

from mhb.figlib import FULL, figure

L, R, N = 7.5, 0.72, 14
XS = [L * (1 - R ** k) for k in range(N)] + [L + 0.6 * j for j in range(3)]
A = 1 + N    # the index of a: the second point after the copy of omega
SEG = XS[:A]
assert len(SEG) == N + 1 and all(x < XS[A] for x in SEG)

ALT = ("A row of dots: a copy of omega crowding toward a point, then three more dots. The second of the three extra "
       "dots is marked a. A brace under all the dots to the left of a is marked W sub a, the initial segment of a.")


@figure("f3-wo-segments", size=(FULL * 0.8, 1.0), alt=ALT)
def segments(c):
    c.segment((0, 0), (XS[-1] + 0.4, 0), color="light")
    for i, x in enumerate(XS):
        c.point((x, 0), color="accent" if i == A else "ink", r=1.8 if i == A else (1.4 if x > L - 0.3 else 1.0))
    c.label((XS[A], 0), "a", pos="above", color="accent")
    c.brace((XS[A - 1] + 0.1, -0.25), (0, -0.25), label="W_a")
