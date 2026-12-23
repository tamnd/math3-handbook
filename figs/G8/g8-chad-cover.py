"""G8, Chapter 8, fig:chad-cover.

(a) The regular octagon with the angles pi/4 and its images under words of length at most 2 in the side pairings of
g8chadkit.py. Eight octagons meet at a corner, so the sides lie on full geodesics, and the picture draws these. The side pairing a moves along the horizontal diameter, and b along the vertical one. The lifts from p of
the loop a (through ap to a^2 p) and of the loop b (to bp). (b) The octagon with the two loops. Opposite sides are glued.

The program checks the angles of the octagon and the gluing (in the kit), and prints the length of the loops.
"""

from g8chadkit import IN8, OCT, SIDE, Disc, arc, dist, ends, glue, xy
from mhb.figlib import FULL, figure

TILES, seen, layer = [OCT], {(0.0, 0.0)}, [(0j, OCT)]
WORDS = [()]
for depth in range(2):
    words = []
    for w in WORDS:
        for k in range(8):
            def f(z, w=w, k=k):
                z = glue(k, z)
                for j in reversed(w):
                    z = glue(j, z)
                return z
            c = f(0j)
            name = (round(c.real, 6) + 0.0, round(c.imag, 6) + 0.0)
            if name not in seen:
                seen.add(name)
                words.append(w + (k,))
                TILES.append([f(z) for z in OCT])
    WORDS = words
A, A2, B = SIDE[0], glue(0, SIDE[0]), SIDE[2]
assert abs(dist(0j, A) - 2 * IN8) < 1e-9 and abs(dist(0j, A2) - 4 * IN8) < 1e-9
print("tiles", len(TILES), "length of the loops", round(2 * IN8, 5))
ALT = ("On the left a disc filled with curved octagons. A line leads from the middle p of the central octagon through "
       "the middle of the next octagon to the middle of the third, and another line leads up. On the right one octagon "
       "with two segments through its middle that join opposite sides.")


@figure("g8-chad-cover", size=(FULL, 2.75), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def picture(a, b):
    d = Disc(a)
    done = set()
    for t in TILES:
        for i in range(8):
            z, w = sorted(ends(t[i], t[(i + 1) % 8]), key=lambda u: (round(u.real, 6), round(u.imag, 6)))
            name = (round(z.real, 5), round(z.imag, 5), round(w.real, 5), round(w.imag, 5))
            if name in done or abs(z - w) < 0.05:
                continue
            done.add(name)
            a.path(xy(arc(z, w, max(6, int(30 * abs(z - w))))), color="muted", width=0.45)
    d.path([z for i in range(8) for z in arc(OCT[i], OCT[(i + 1) % 8], 20)], closed=True, color="ink", width=1.0)
    d.seg(0j, A2, color="series1", width=1.4)
    d.seg(0j, B, color="series2", width=1.4)
    d.dot(0j, "p", pos="below left")
    d.dot(A, "ap", pos="below left")
    d.dot(A2, "a^2p", pos="right")
    d.dot(B)
    d.label(1j, "bp", pos="above")
    e = Disc(b, rim=False)
    e.path([z for i in range(8) for z in arc(OCT[i], OCT[(i + 1) % 8], 20)], closed=True, color="ink", width=1.0)
    for k, c, name in ((0, "series1", "a"), (2, "series2", "b")):
        m = SIDE[k] / abs(SIDE[k]) * abs(arc(OCT[7], OCT[0], 2)[1])
        b.path(xy([-m, m]), color=c, width=1.4)
        b.arrow(((-0.5 * m).real, (-0.5 * m).imag), ((0.62 * m).real, (0.62 * m).imag), color=c, width=1.4)
        e.label(0.7 * m, name, pos="above" if k == 0 else "right", color=c, size="normalsize")
        for s in (1, -1):
            e.label(s * m, name, pos=("right" if s > 0 else "left") if k == 0 else ("above" if s > 0 else "below"))
    e.dot(0j, "p", pos="below left")
