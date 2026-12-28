"""G14, Chapter 3, fig:cpsp-bott. The nonzero numbers h^q of Omega^p(m) on projective 3-space for m from -6 to 6.

The program checks the formula by the Euler characteristic from the Koszul sequence and by the symmetry of duality.
"""

from math import comb

from mhb.figlib import FULL, figure

N, LOW, HIGH = 3, -6, 6


def bott(p, q, m):
    if q == 0 and m > p:
        return comb(m + N - p, m) * comb(m - 1, p)
    if q == p and m == 0:
        return 1
    if q == N and m < p - N:
        return comb(p - m, -m) * comb(-m - 1, N - p)
    return 0


def chi_line(m):
    return (m + 3) * (m + 2) * (m + 1) // 6


def chi(p, m):
    return sum((-1) ** q * bott(p, q, m) for q in range(N + 1))


for m in range(LOW, HIGH + 1):
    assert chi(0, m) == chi_line(m)
    for p in range(1, N + 1):
        assert chi(p, m) + chi(p - 1, m) == comb(N + 1, p) * chi_line(m - p)
    for p in range(N + 1):
        for q in range(N + 1):
            assert bott(p, q, m) == bott(N - p, N - q, -m)

ALT = ("Four tables, one for each p from 0 to 3, with the rows q = 0 to 3 and the columns m = -6 to 6. The row q = 0 "
       "has numbers to the right of m = p, the row q = 3 has numbers to the left of m = p - 3. In the column m = 0 "
       "there is one number 1, in the row q = p. All other places are dots.")


@figure("g14-cpsp-bott", size=(FULL, 3.55), alt=ALT)
def places(c):
    w, h = 1.0, 0.52
    for p in range(N + 1):
        top = -2.75 * p
        c.label((LOW - 1.5, top + 1.5 * h), f"p = {p}", pos="left", size="small")
        for q in range(N + 1):
            y = top + q * h
            c.label((LOW - 0.65, y), str(q), pos="left", size="scriptsize", color="muted")
            for m in range(LOW, HIGH + 1):
                v = bott(p, q, m)
                if v:
                    color = "series1" if q == 0 and m > p else "series3" if m == 0 else "series2"
                    c.region([(m * w - 0.46, y - h / 2 + 0.03), (m * w + 0.46, y - h / 2 + 0.03),
                              (m * w + 0.46, y + h / 2 - 0.03), (m * w - 0.46, y + h / 2 - 0.03)], color=color, k=0.8)
                    c.label((m * w, y), str(v), pos="center", size="scriptsize")
                else:
                    c.point((m * w, y), color="muted", r=0.6)
    c.label((LOW - 0.65, 4 * h - 0.02), "q", pos="left", size="scriptsize", color="muted")
    for m in range(LOW, HIGH + 1):
        c.label((m * w, -2.75 * N - h / 2 - 0.05), str(m), pos="below", size="footnotesize")
    c.label((HIGH + 0.6, -2.75 * N - h / 2 - 0.05), "m", pos="below right", size="small")
