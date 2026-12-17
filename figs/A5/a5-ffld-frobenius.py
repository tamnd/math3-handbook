"""A5, Chapter 5, fig:ffld-frobenius. The Frobenius map a -> a^2 on F_16 as a permutation.

F_16 = F_2[x]/(x^4 + x + 1), alpha the class of x. Frob(alpha^k) = alpha^(2k mod 15) and Frob(0) = 0. The cycles are
(0), (1), (alpha^5 alpha^10), (alpha alpha^2 alpha^4 alpha^8), (alpha^3 alpha^6 alpha^12 alpha^9) and
(alpha^7 alpha^14 alpha^13 alpha^11), of lengths 1, 1, 2, 4, 4, 4. The fixed points are F_2, the points with
Frob^2(a) = a are F_4 = {0, 1, alpha^5, alpha^10}, and Frob has order 4. Each cycle is the set of conjugates of
its elements over F_2, the roots of one irreducible factor of x^16 - x. The program computes the cycles from the
field and checks them.
"""

import math

from mhb.figlib import figure

F = 0b10011


def mul(a, b, f=F, n=4):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> n & 1:
            a ^= f
    return r


POW = [1]
for _ in range(14):
    POW.append(mul(POW[-1], 0b10))
LOG = {v: k for k, v in enumerate(POW)}

seen, CYCLES = set(), []
for a in range(16):
    if a in seen:
        continue
    cyc = [a]
    while mul(cyc[-1], cyc[-1]) != a:
        cyc.append(mul(cyc[-1], cyc[-1]))
    seen |= set(cyc)
    CYCLES.append(cyc)
NAMED = [[None if a == 0 else LOG[a] for a in cyc] for cyc in CYCLES]
NAMED = [ks if ks[0] is None else ks[ks.index(min(ks)):] + ks[:ks.index(min(ks))] for ks in NAMED]
NAMED.sort(key=lambda ks: (len(ks), -1 if ks[0] is None else ks[0]))
assert NAMED == [[None], [0], [5, 10], [1, 2, 4, 8], [3, 6, 12, 9], [7, 14, 13, 11]]
assert sorted(len(cyc) for cyc in CYCLES) == [1, 1, 2, 4, 4, 4]
ORDER = 4  # the lcm of the lengths
assert all(len(cyc) in (1, 2, 4) for cyc in CYCLES)
F4 = [a for cyc in CYCLES if len(cyc) <= 2 for a in cyc]
assert sorted(F4) == sorted([0, 1, POW[5], POW[10]])

ALT = ("Six groups of dots with arrows, the cycles of the map a to a squared on F 16. The dots 0 and 1 each have a loop "
       "arrow to themselves. Alpha to the 5 and alpha to the 10 swap. Then three cycles of four: alpha to alpha "
       "squared to alpha to the 4 to alpha to the 8 and back; alpha cubed to alpha to the 6 to alpha to the 12 to alpha "
       "to the 9; alpha to the 7 to alpha to the 14 to alpha to the 13 to alpha to the 11. A bracket under the first "
       "three groups marks F 4.")


def name(k):
    return "0" if k is None else ("1" if k == 0 else (r"\alpha" if k == 1 else rf"\alpha^{{{k}}}"))


def ring(c, centre, ks, r):
    n = len(ks)
    cx, cy = centre
    if n == 1:
        c.point((cx, cy - 0.15))
        c.label((cx, cy - 0.15), name(ks[0]), pos="below", size="footnotesize")
        c.arc((cx, cy + 0.08), 0.22, -60, 240, color="accent", width=0.8, arrow="->")
        return
    angles = [90 - 360 * i / n for i in range(n)] if n == 4 else [180, 0]
    pts = [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in angles]
    for i in range(n):
        a0, a1 = angles[i], angles[(i + 1) % n]
        if n == 2:
            a0, a1 = (180, 0) if i == 0 else (0, -180)
        # clockwise arc from a0 to a1, cut short at both ends
        span = (a0 - a1) % 360
        ts = [math.radians(a0 - 22 - (span - 44) * s / 24) for s in range(25)]
        c.path([(cx + r * math.cos(t), cy + r * math.sin(t)) for t in ts], color="accent", width=0.8, arrow="->")
    for (x, y), k, t in zip(pts, ks, angles):
        c.point((x, y))
        c.label((x, y), name(k), pos=t, size="footnotesize", gap=2.5)


@figure("a5-ffld-frobenius", size=(5.3, 1.7), alt=ALT)
def frob(c):
    xs = [0, 0.85, 2.0, 3.85, 5.6, 7.35]
    for x, ks in zip(xs, NAMED):
        ring(c, (x, 0), ks, 0.5 if len(ks) == 4 else 0.42)
    c.brace((2.45, -0.85), (-0.3, -0.85), label=r"\mathbb{F}_4", size="footnotesize")
    c.view(-0.6, 8.1, -1.25, 0.95)
