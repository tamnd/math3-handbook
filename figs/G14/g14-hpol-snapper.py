"""G14, Chapter 9, fig:hpol-snapper. The Euler characteristics (a + 1)(b + 1) of O(a, b) on P^1 x P^1."""

from mhb.figlib import figure

R = range(-4, 3)


def h(i, a):                          # the cohomology of O(a) on P^1
    return max(a + 1, 0) if i == 0 else max(-a - 1, 0)


def chi(a, b):                        # by the Kuenneth formula
    return sum((-1) ** (i + j) * h(i, a) * h(j, b) for i in (0, 1) for j in (0, 1))


assert all(chi(a, b) == (a + 1) * (b + 1) for a in R for b in R)
assert all((chi(a, b) == 0) == (a == -1 or b == -1) for a in R for b in R)

ALT = ("A square of the lattice points (a, b) with a and b from -4 to 2. At each point stands the number (a + 1)(b + 1). A "
       "vertical line at a = -1 and a horizontal line at b = -1 carry zeros. In the regions at the upper right and the "
       "lower left the numbers go up to 9, in the two other regions they go down to -9.")


@figure("g14-hpol-snapper", size=(4.8, 3.3), alt=ALT)
def snapper(c):
    lo, hi, s = R[0] - 0.5, R[-1] + 0.5, 1.35
    for x0, x1, y0, y1, color in ((-1, hi, -1, hi, "series1"), (lo, -1, lo, -1, "series1"), (lo, -1, -1, hi, "series2"),
                                  (-1, hi, lo, -1, "series2")):
        c.region([(s * x, y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], color=color, k=0.88)
    for t in (*R, R[-1] + 1):         # the two lines of zeros, with a gap at each number
        up = t - 0.3 if t in R else hi
        c.segment((-s, max(t - 0.7, lo)), (-s, up), color="ink", width=0.9)
        c.segment((s * max(t - 0.8, lo), -1), (s * (t - 0.2 if t in R else hi), -1), color="ink", width=0.9)
    for a in R:
        for b in R:
            v = chi(a, b)
            c.label((s * a, b), str(v), pos="center", size="small",
                    color="ink" if v == 0 else "series1" if v > 0 else "series2")
    for t in R:
        c.label((s * t, lo - 0.05), str(t), pos="below", size="footnotesize", color="muted")
        c.label((s * lo - 0.05, t), str(t), pos="left", size="footnotesize", color="muted")
    c.label((s * hi + 0.1, lo - 0.05), "a", pos="below right", size="small")
    c.label((s * lo - 0.05, hi + 0.1), "b", pos="above left", size="small")
