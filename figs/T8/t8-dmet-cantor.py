"""T8, Chapter 11, fig:dmet-cantor. Three levels of the Cantor set of Section 11.5 for tau = 5/2.

Level k has the closed intervals of length (2n)^(-tau) round the reduced fractions a/q with n < q <= 2n, for n = 3, 30, 550. The second and the
third row show one interval of the row above, enlarged, with all intervals of the next level that lie in it. The program checks that
the intervals of each level are not longer than the gaps 1/(8n^2).
"""

from math import gcd

from mhb.figlib import figure

TAU = 2.5
NS = (3, 30, 550)


def inside(lo, hi, n):
    """The centers a/q with n < q <= 2n whose interval lies in [lo, hi]."""
    half = (2 * n) ** -TAU / 2
    out = []
    for q in range(n + 1, 2 * n + 1):
        for a in range(int(lo * q), int(hi * q) + 2):
            if gcd(a, q) == 1 and lo <= a / q - half and a / q + half <= hi:
                out.append((a / q, a, q))
    return sorted(out)


for n in NS:
    assert (2 * n) ** -TAU <= 1 / (8 * n * n)
LEVELS, PICK = [], []
lo, hi = 0.0, 1.0
for n in NS:
    got = inside(lo, hi, n)
    half = (2 * n) ** -TAU / 2
    assert all(y[0] - x[0] >= 2 * half + 1 / (8 * n * n) - 1e-12 for x, y in zip(got, got[1:]))
    LEVELS.append((lo, hi, half, got))
    middle = min(got, key=lambda t: abs(t[0] - lo - 0.41 * (hi - lo)))
    PICK.append(middle)
    lo, hi = middle[0] - half, middle[0] + half
assert len(LEVELS[0][3]) == 8 and all(len(v[3]) >= 5 for v in LEVELS)
assert 2 * LEVELS[2][2] / (LEVELS[2][1] - LEVELS[2][0]) < 0.001

ALT = ("Three rows. The first is the line from 0 to 1 with eight short intervals round the fractions with the denominators 4, 5 and 6. Dashed "
       "lines lead from the ends of one of them to the ends of the second row, which shows it enlarged, with several much "
       "shorter intervals. The third row shows one of these, enlarged, and its intervals look like thin strokes.")


@figure("t8-dmet-cantor", size=(5.2, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.09, 1.03, -0.42, 2.65)
    for k, (a, b, half, got) in enumerate(LEVELS):
        y = 2.2 - k
        s = 1 / (b - a)
        c.segment((0, y), (1, y), color="muted", width=0.5)
        c.label((-0.02, y), f"E_{k + 1}", pos="left")
        for x, _, _ in got:
            u, w = (x - a) * s, half * s
            if 2 * w > 0.0015:
                c.polygon([(u - w, y - 0.11), (u + w, y - 0.11), (u + w, y + 0.11), (u - w, y + 0.11)], color=None, fill="accent")
            else:
                c.segment((u, y - 0.11), (u, y + 0.11), color="accent", width=0.6)
        x, p, q = PICK[k]
        u, w = (x - a) * s, half * s
        if k < 2:
            c.segment((u - w, y - 0.13), (0, y - 0.86), color="muted", width=0.4, dash="dashed")
            c.segment((u + w, y - 0.13), (1, y - 0.86), color="muted", width=0.4, dash="dashed")
            c.label((u, y + 0.11), rf"\frac{{{p}}}{{{q}}}", pos="above", size="footnotesize", gap=1.4)
    c.label((0, 2.09), "0", pos="below", size="footnotesize")
    c.label((1, 2.09), "1", pos="below", size="footnotesize")
