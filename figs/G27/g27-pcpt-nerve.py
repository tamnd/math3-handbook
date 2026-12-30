"""G27, Chapter 2, fig:pcpt-nerve. Two covers and their nerves.

(a) The annulus 0.6 < |z| < 1 is covered by three open bands, the points with argument within 75 degrees of 90, 210
and 330 degrees. (b) Three open discs of radius 0.8 with centres at distance 0.6 from the origin. The program decides
on a fine polar grid which pairs and triples of members have a common point, and checks that the nerve of (a) is the
boundary of a triangle (all three edges, no 2-simplex) and that the nerve of (b) is the full triangle.
"""

import itertools
import math

from mhb.figlib import FILL, FULL, figure, tint

R_IN, R_OUT = 0.6, 1.0
MID = [90, 210, 330]
HALF_WIDTH = 75
COLOURS = ["series1", "series2", "series3"]


def in_band(p, i):
    r = math.hypot(*p)
    if not R_IN < r < R_OUT:
        return False
    a = math.degrees(math.atan2(p[1], p[0]))
    d = (a - MID[i] + 180) % 360 - 180
    return abs(d) < HALF_WIDTH


DISC_C = [(0.6 * math.cos(math.radians(a)), 0.6 * math.sin(math.radians(a))) for a in MID]
DISC_R = 0.8


def in_disc(p, i):
    return math.dist(p, DISC_C[i]) < DISC_R


GRID = [(r / 100 * math.cos(math.radians(t / 2)), r / 100 * math.sin(math.radians(t / 2)))
        for r in range(0, 220) for t in range(720)]


def nerve(member):
    simp = set()
    for k in (1, 2, 3):
        for s in itertools.combinations(range(3), k):
            if any(all(member(p, i) for i in s) for p in GRID):
                simp.add(s)
    return simp


NA = nerve(in_band)
NB = nerve(in_disc)
EDGES = {(0, 1), (0, 2), (1, 2)}
assert EDGES <= NA and (0, 1, 2) not in NA
assert EDGES <= NB and (0, 1, 2) in NB

ALT = ("Two panels. (a) On the left an annulus covered by three overlapping curved bands in three colours; each two "
       "bands overlap near one end, and no point lies in all three. On the right the nerve: three coloured vertices "
       "joined by three edges, a triangle that is not filled. (b) On the left three overlapping discs in three "
       "colours with a region in the middle common to all three. On the right the nerve: a filled triangle with three "
       "coloured vertices.")


def band(i, n=60):
    a0, a1 = MID[i] - HALF_WIDTH, MID[i] + HALF_WIDTH
    out = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        out.append((R_OUT * math.cos(t), R_OUT * math.sin(t)))
    for k in range(n, -1, -1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        out.append((R_IN * math.cos(t), R_IN * math.sin(t)))
    return out


TRI = [(3.2 + 0.75 * math.cos(math.radians(a)), 0.75 * math.sin(math.radians(a)) - 0.1) for a in MID]


def draw_nerve(c, full):
    if full:
        c.region(TRI, color="muted", k=0.75)
    for p, q in itertools.combinations(TRI, 2):
        c.segment(p, q, color="ink", width=1.0)
    for i, p in enumerate(TRI):
        c.point(p, rf"U_{i}", color=COLOURS[i], r=2.2, size="footnotesize")


@figure("g27-pcpt-nerve", size=(FULL * 0.9, 1.6), panels=2, alt=ALT)
def plot(a, b):
    for i in range(3):
        a.path(band(i), color=COLOURS[i], width=0.9, closed=True, fill=tint(COLOURS[i], 0.8), opacity=0.45,
               layer=FILL)
        a.label((0.8 * math.cos(math.radians(MID[i])), 0.8 * math.sin(math.radians(MID[i]))), rf"U_{i}",
                pos="center", size="scriptsize")
    draw_nerve(a, False)
    for i in range(3):
        b.circle(DISC_C[i], DISC_R, color=COLOURS[i], width=0.9, fill=tint(COLOURS[i], 0.8), opacity=0.4,
                 layer=FILL)
    draw_nerve(b, True)
    for c in (a, b):
        c.view(-1.5, 4.45, -1.3, 1.5)
