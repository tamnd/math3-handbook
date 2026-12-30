"""G27, Chapter 2, fig:pcpt-michael. The step (2) => (3) of Michael's theorem on a line.

Three families of open intervals V_1, V_2, V_3 (each finite, so locally finite) cover the window [0, 10]. The program
cuts each interval of V_n by W_1 u ... u W_(n-1), where W_m is the union of V_m, by exact arithmetic on intervals with
open or closed ends. It checks that V_1 alone does not cover, that each cut set lies in its interval, that the cut
sets cover each sample point of [0, 10], and that some cut set has a closed end, so it is not open.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

V = {
    1: [(Fr(1, 2), Fr(5, 2)), (Fr(4), Fr(6))],
    2: [(Fr(3, 2), Fr(9, 2)), (Fr(11, 2), Fr(8))],
    3: [(Fr(-1), Fr(1)), (Fr(7), Fr(11))],
}


def in_open(x, iv):
    return iv[0] < x < iv[1]


def cut(iv, earlier):
    """The set iv minus the union of the open intervals `earlier`, as pieces (a, b, a_closed, b_closed)."""
    pieces = [(iv[0], iv[1], False, False)]
    for a, b in earlier:
        out = []
        for lo, hi, lc, hc in pieces:
            if b <= lo or a >= hi:
                out.append((lo, hi, lc, hc))
                continue
            if a > lo or (a == lo and lc):
                out.append((lo, a, lc, True))
            if b < hi or (b == hi and hc):
                out.append((b, hi, True, hc))
        pieces = [p for p in out if p[0] < p[1] or (p[0] == p[1] and p[2] and p[3])]
    return pieces


def member(x, p):
    lo, hi, lc, hc = p
    return (lo < x or (lc and x == lo)) and (x < hi or (hc and x == hi))


CUT = {}
for n in (1, 2, 3):
    earlier = [iv for m in range(1, n) for iv in V[m]]
    CUT[n] = [(iv, cut(iv, earlier)) for iv in V[n]]

SAMPLES = [Fr(k, 8) for k in range(0, 81)]
assert any(not any(in_open(x, iv) for iv in V[1]) for x in SAMPLES)
for n in CUT:
    for iv, ps in CUT[n]:
        for p in ps:
            assert iv[0] <= p[0] and p[1] <= iv[1]
for x in SAMPLES:
    assert any(member(x, p) for n in CUT for _, ps in CUT[n] for p in ps), x
assert any(p[2] or p[3] for n in (2, 3) for _, ps in CUT[n] for p in ps)

ALT = ("Two rows over a horizontal line segment. In the top part three levels of open intervals in three colours: "
       "level V 1 has two intervals with a gap between them, level V 2 has two intervals, and level V 3 has two "
       "intervals at the two ends. In the bottom row, on one line, the cut pieces in the same colours: the pieces of "
       "V 1 are unchanged, the pieces of V 2 and V 3 are shorter and have a filled dot at each end that they keep. "
       "The pieces fill the whole line without gaps.")

COLOURS = {1: "series1", 2: "series2", 3: "series3"}


def end_mark(c, x, y, closed, colour):
    if -0.5 <= x <= 10.5:
        c.point((float(x), y), r=1.4, color=colour, hollow=not closed)


@figure("g27-pcpt-michael", size=(FULL * 0.95, 1.8), panels=1, alt=ALT)
def plot(c):
    lo, hi = -0.5, 10.5
    for n in (1, 2, 3):
        y = 2.4 - 0.45 * (n - 1)
        col = COLOURS[n]
        for a, b in V[n]:
            c.segment((max(float(a), lo), y), (min(float(b), hi), y), color=col, width=1.4)
            end_mark(c, a, y, False, col)
            end_mark(c, b, y, False, col)
        c.label((lo, y), rf"\mathcal{{V}}_{n}", pos="left", size="footnotesize")
    y = 0.4
    c.segment((lo, y), (hi, y), color="light", width=0.5)
    for n in (1, 2, 3):
        col = COLOURS[n]
        for _, ps in CUT[n]:
            for a, b, ac, bc in ps:
                c.segment((max(float(a), lo), y), (min(float(b), hi), y), color=col, width=1.4)
                end_mark(c, a, y, ac, col)
                end_mark(c, b, y, bc, col)
    c.label((lo, y), "V'", pos="left", size="footnotesize")
    c.view(-1.3, 10.6, 0.1, 2.7)
