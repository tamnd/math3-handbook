"""T4, Chapter 7, fig:eccr-opening.

The 104 affine points of y^2 = x^3 + x + 1 over F_101 as small dots on the square [0, 100]^2, and the first ten
multiples G, 2G, ..., 10G of G = (8, 4) as larger dots, joined in order by a broken line and numbered 1 to 10.

The method: the program lists the points by testing every pair (x, y), checks that there are 104 of them, computes
the multiples with the chord-and-tangent formulas modulo 101 and checks that G has order 105 and that 2G = (91, 1),
3G = (89, 33) and 4G = (21, 30), as the text says.
"""

from mhb.figlib import figure

P = 101


def add(A, B):
    if A is None:
        return B
    if B is None:
        return A
    if A[0] == B[0] and (A[1] + B[1]) % P == 0:
        return None
    if A == B:
        lam = (3 * A[0] * A[0] + 1) * pow(2 * A[1], -1, P) % P
    else:
        lam = (B[1] - A[1]) * pow(B[0] - A[0], -1, P) % P
    x = (lam * lam - A[0] - B[0]) % P
    return (x, (lam * (A[0] - x) - A[1]) % P)


PTS = [(x, y) for x in range(P) for y in range(P) if (y * y - x ** 3 - x - 1) % P == 0]
assert len(PTS) == 104
G = (8, 4)
MULT, R = [], None
for _ in range(105):
    R = add(R, G)
    MULT.append(R)
assert MULT[-1] is None and all(m is not None for m in MULT[:-1])
assert MULT[1] == (91, 1) and MULT[2] == (89, 33) and MULT[3] == (21, 30)
assert MULT[65] == (32, 28)
TEN = MULT[:10]

ALT = ("A square plot with x and y from 0 to 100. About a hundred small grey dots, the points of y^2 = x^3 + x + 1 "
       "modulo 101, are spread over the square with no pattern. Ten larger dots, numbered 1 to 10, are the "
       "multiples of G = (8, 4), joined in order by a broken line that jumps back and forth across the square: "
       + ", ".join(f"{k + 1}G = {p}" for k, p in enumerate(TEN)) + ".")


@figure("t4-eccr-opening", size=(3.6, 3.6), aspect="equal", alt=ALT)
def opening(c):
    c.view(-14, 108, -14, 108)
    c.polygon([(0, 0), (100, 0), (100, 100), (0, 100)], color="light", width=0.5)
    for t in (0, 50, 100):
        c.label((t, 0), str(t), pos="below", size="footnotesize")
        c.label((0, t), str(t), pos="left", size="footnotesize")
    c.label((50, -9), "x", pos="below", size="footnotesize")
    c.label((-9, 50), "y", pos="left", size="footnotesize")
    for p in PTS:
        c.point(p, color="muted", r=0.9)
    c.polyline(TEN, color="accent", width=0.7)
    for k, p in enumerate(TEN):
        c.point(p, color="accent", r=1.9)
        c.label(p, str(k + 1), pos="auto", size="footnotesize")
