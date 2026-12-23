"""G13, Chapter 5, fig:mph-closed-points. The closed points of the line over F_2 with a residue field of degree 1 to 5.

A polynomial over F_2 is a whole number, whose binary digits are the coefficients. The program finds the irreducible
polynomials of the degrees 1 to 5 by division.
"""

from mhb.figlib import FULL, figure, tint


def rest(a, b):
    """The remainder of a on division by b."""
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


COUNT = {d: sum(all(rest(g, h) for h in range(2, 1 << (d // 2 + 1))) for g in range(1 << d, 2 << d)) for d in range(1, 6)}
assert COUNT == {1: 2, 2: 1, 3: 2, 4: 3, 5: 6}
assert all(sum(d * COUNT[d] for d in COUNT if n % d == 0) == 2 ** n for n in range(1, 6))

STEP, DOT, PAD, H = 0.62, 0.3, 0.24, 0.2
ALT = ("Five columns for the degrees 1 to 5. In each column a point of the line is a frame that holds as many dots as its degree. "
       "There are two frames with one dot, one frame with two dots, two frames with three dots, three frames with four dots and six "
       "frames with five dots. Below the columns are the residue fields with 2, 4, 8, 16 and 32 elements.")


@figure("g13-mph-closed-points", size=(FULL, 2.6), alt=ALT)
def closed_points(c):
    x = 0.0
    c.segment((-1.0, -0.4), (12.3, -0.4), color="ink", width=1.0)
    for d, n in COUNT.items():
        w = DOT * (d - 1)
        m = x + max(w, 1.0) / 2
        for k in range(n):
            y = STEP * k + 0.05
            c.path([(m - w / 2 - PAD, y - H), (m + w / 2 + PAD, y - H), (m + w / 2 + PAD, y + H), (m - w / 2 - PAD, y + H)],
                   color="muted", width=0.7, closed=True, fill=tint("accent", 0.88), layer=0)
            for j in range(d):
                c.point((m - w / 2 + DOT * j, y), color="accent", r=2.0)
        c.label((m, -0.4), rf"\mathbb{{F}}_{{{2 ** d}}}" if d > 1 else r"\mathbb{F}_2", pos="below", gap=6)
        c.label((m, -1.25), rf"N_{d} = {n}", pos="center", size="footnotesize")
        x += max(w, 1.0) + 1.55
