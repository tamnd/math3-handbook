"""A9, Chapter 2, fig:sltw-strings. The diagram of a9-sltw-weight-diagram cut into strings."""

from mhb.figlib import FULL, figure

START = {-4: 1, -3: 0, -2: 3, -1: 1, 0: 4, 1: 1, 2: 3, 3: 0, 4: 1}
left, SUMMANDS = dict(START), []
for m in range(4, -1, -1):          # take off the longest string first
    for _ in range(left[m]):
        SUMMANDS.append(m)
    n = left[m]
    for w in range(m, -m - 1, -2):
        left[w] -= n
assert SUMMANDS == [4, 2, 2, 1, 0] and not any(left.values())

DX, DY = 0.8, 0.42
ALT = ("Five rows of dots over the integers from -4 to 4, one row for each irreducible summand: V(4) with the weights "
       "-4, -2, 0, 2, 4, two rows V(2) with -2, 0, 2, one row V(1) with -1, 1, and one row V(0) with 0.")


@figure("a9-sltw-strings", size=(FULL, 1.8), alt=ALT)
def strings(c):
    for w in range(-4, 5):
        c.label((w * DX, -0.2), str(w), pos="center", size="footnotesize")
    c.segment((-4.5 * DX, 0.05), (4.5 * DX, 0.05), color="muted", width=0.5)
    for r, m in enumerate(SUMMANDS):
        y = (r + 1) * DY
        if m:
            c.segment((-m * DX, y), (m * DX, y), color="accent", width=0.8)
        for w in range(-m, m + 1, 2):
            c.point((w * DX, y), color="ink", r=2.6)
        c.label((5.4 * DX, y), f"V({m})", pos="center", size="footnotesize")
