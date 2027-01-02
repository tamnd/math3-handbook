"""G25, Chapter 5, fig:fnpl-small. The plane of order 4 built from a hyperoval H = {1, ..., 6}.

The points off H are the 15 matchings of H, and the passants are the 6 factorizations. The program finds all of
them, checks that each matching is in exactly two factorizations, and draws the secant 12 and the two passants
through the matching {12, 34, 56}.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

H = (1, 2, 3, 4, 5, 6)


def matchings(s):
    if not s:
        return [[]]
    a, rest = s[0], s[1:]
    out = []
    for b in rest:
        r = tuple(x for x in rest if x != b)
        out += [[(a, b)] + m for m in matchings(r)]
    return out


M = [frozenset(m) for m in matchings(H)]
F = [f for f in combinations(M, 5) if len(set().union(*f)) == 15]
assert len(M) == 15 and len(F) == 6
assert all(sum(m in f for f in F) == 2 for m in M)
M0 = frozenset({(1, 2), (3, 4), (5, 6)})
SECANT = sorted((m for m in M if (1, 2) in m), key=sorted)
PASS = [sorted((m for m in f if m != M0), key=sorted) for f in F if M0 in f]
assert len(SECANT) == 3 and len(PASS) == 2


def name(m):
    return r"\,".join(f"{a}{b}" for a, b in sorted(m))


ALT = ("Two panels. Left: a horizontal line with five points, the points 1 and 2 of H and the three matchings "
       "12 34 56, 12 35 46 and 12 36 45. Right: two lines that start at the point 12 34 56. The upper line has the "
       "matchings 13 25 46, 14 26 35, 15 24 36 and 16 23 45, and the lower line has 13 26 45, 14 25 36, "
       "15 23 46 and 16 24 35.")


@figure("g25-fnpl-small", size=(FULL * 0.9, 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def plot(a, b):
    xs = [0.0, 1.0, 2.2, 3.4, 4.6]
    a.segment((-0.4, 0), (5.0, 0), color="ink", width=0.8)
    a.point((xs[0], 0), "1", pos="below", r=2.3, color="accent")
    a.point((xs[1], 0), "2", pos="below", r=2.3, color="accent")
    for k, (x, m) in enumerate(zip(xs[2:], SECANT)):
        a.point((x, 0), name(m), pos="above" if k % 2 == 0 else "below", r=2.0, size="footnotesize")
    a.text((2.3, -1.2), "the secant 12", size="footnotesize")
    b.point((0, 0), name(M0), pos="left", r=2.3, size="footnotesize")
    for line, s in zip(PASS, (1, -1)):
        b.segment((0, 0), (4.9, 0.45 * 4.9 * s), color="ink", width=0.8)
        for k, m in enumerate(line, start=1):
            b.point((1.1 * k, 0.45 * 1.1 * k * s), name(m), pos="above left" if s > 0 else "below left", r=2.0,
                    size="footnotesize")
