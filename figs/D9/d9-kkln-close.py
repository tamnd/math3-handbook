"""D9, Chapter 7, fig:kkln-close. The distance from f to the best function of k of its bits, against k, for three
functions on 15 bits: Tribes_{3,5}, the majority of 15, and the read-once formula phi of Section 7.7.

The program builds the three functions and computes, for each k, the distance of sgn E[f | x_J] for a set J of
size k that the Go function BestBySize finds. The Go test TestBestBySize checks that no set of size k does better.
The program checks the counts of wrong points, the step of tribes at 2401/32768 = 2^-3 (7/8)^4, and that each curve
decreases.
"""

from fractions import Fraction

from mhb.figlib import figure, style

N = 15
P = 1 << N


def bit(x, i):  # True when x_i = -1, which is "true"
    return (x >> (i - 1)) & 1 == 1


def tribes(x):
    return -1 if any((x >> (3 * t)) & 7 == 7 for t in range(5)) else 1


def majority(x):
    return -1 if bin(x).count("1") > N // 2 else 1


def phi(x):
    b = lambda i: bit(x, i)
    d = b(2) and (b(1) or (b(8) and b(10)))
    e = (b(3) and b(6) and b(13) and b(15)) or (b(5) and b(14)) or (b(4) and b(7)) or (b(9) and b(11))
    return -1 if b(12) and (d or e) else 1


def wrong(v, j):
    s = {}
    for x, y in enumerate(v):
        s[x & j] = s.get(x & j, 0) + y
    return sum(1 for x, y in enumerate(v) if (1 if s[x & j] >= 0 else -1) != y)


FUNCS = {
    "tribes": (tribes, [15961, 13983, 12571, 11865, 10543, 9499, 8281, 8239, 6811, 5145, 5145, 4459, 2401, 2401,
                        2401, 0],
               [0, 1, 3, 7, 27, 31, 63, 223, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767]),
    "majority": (majority, [16384, 12952, 12952, 11104, 11104, 9592, 9592, 8192, 8192, 6792, 6792, 5280, 5280, 3432,
                            3432, 0], [(1 << k) - 1 for k in range(N + 1)]),
    "phi": (phi, [11929, 4455, 4455, 4231, 3623, 3207, 2583, 2439, 1431, 729, 675, 297, 297, 297, 297, 0],
            [0, 2048, 2049, 2058, 2074, 2138, 3402, 3418, 11610, 11611, 11739, 12251, 12255, 12287, 16383, 32767]),
}
DIST = {}
for name, (f, counts, sets) in FUNCS.items():
    v = [f(x) for x in range(P)]
    for k in range(N + 1):
        assert bin(sets[k]).count("1") == k and wrong(v, sets[k]) == counts[k], (name, k)
    assert all(a >= b for a, b in zip(counts, counts[1:]))
    DIST[name] = [c / P for c in counts]
assert Fraction(2401, P) == Fraction(1, 8) * Fraction(7, 8) ** 4
assert sum(1 for x in range(P) if phi(x) < 0) == 11929
assert abs(DIST["phi"][1] - 0.136) < 5e-4 and abs(DIST["tribes"][0] - 0.4871) < 5e-5

ALT = ("Three falling broken lines over k from 0 to 15, with the distance from 0 to 0.5 on the vertical axis. The "
       "majority starts at 0.5 and falls in steps of two to 0.10 at k = 14. Tribes starts near 0.49 and stays at "
       "0.073 from k = 12 to 14. The formula phi starts at 0.36, falls to 0.14 at k = 1 and to 0.009 at k = 11. All "
       "three reach 0 at k = 15.")


@figure("d9-kkln-close", size=(3.8, 2.5), aspect="auto", alt=ALT)
def close(c):
    c.axes(0, 15.7, 0, 0.5, xlabel="k", ylabel="", xticks=[0, 3, 6, 9, 12, 15], yticks=[0.1, 0.2, 0.3, 0.4, 0.5],
           over=0.03, origin=(0, 0))
    rows = [("majority", "series1", None, r"\operatorname{Maj}_{15}"),
            ("tribes", "series2", "dashed", r"\operatorname{Tribes}_{3,5}"),
            ("phi", "series3", "dotted", r"\varphi")]
    for i, (name, color, dash, text) in enumerate(rows):
        pts = list(enumerate(DIST[name]))
        c.curve(pts, color=color, width=style.CURVE, dash=dash)
        for p in pts:
            c.point(p, color=color, r=1.4)
        y = 0.47 - 0.06 * i
        assert all(DIST[n][k] < y - 0.05 for n in DIST for k in range(9, 16))
        c.curve([(9.5, y), (10.7, y)], color=color, width=style.CURVE, dash=dash)
        c.label((10.8, y), text, pos="right", size="footnotesize", halo=True)
