"""D15, Chapter 12, fig:jsv-times. The exponent of n in the running times of schemes for the permanent.

Each point is the exponent of n in a bound on the running time, with the factors of log n and of 1/epsilon left
out. The filled points are bounds in a report or a journal that we opened: 26 for the time to find the weights in
the ECCC report of 2000 (O(n^26 (log n)^2 log 1/epsilon), printed page 11, which is larger than the time to
sample), and 7 for Bezakova, Stefankovic, Vazirani and Vigoda (2008, O(n^7 log^4 n) for 0-1 matrices, from the
abstract). The hollow points are the claims of two preprints of 2026 that are not refereed: 6 (O(n^6 log^5 n))
and 3 (O~(n^3)). The dashed line at 15 is the bound of thm:jsv-fpras in this chapter, about n^15 up to the
factors of log n and of 1/epsilon^2. The program checks that the points are in order of time and that each
claim is below the published bound before it.
"""

from mhb.figlib import FULL, figure, style

POINTS = [
    (2000, 26, False, r"\text{ECCC 2000}"),
    (2008, 7, False, r"\text{BSVV 2008}"),
    (2026, 6, True, r"\text{CVY 2026}"),
    (2026, 3, True, r"\text{CGVY 2026}"),
]
OURS = 15
YEARS = [p[0] for p in POINTS]
assert YEARS == sorted(YEARS)
assert all(p[2] for p in POINTS if p[0] == 2026)
assert all(p[1] < 7 for p in POINTS if p[2])
assert POINTS[1][1] < OURS < POINTS[0][1]

X0, Y0 = 1998, 0
SX, SY = 0.16, 0.09


def pp(year, e):
    return (SX * (year - X0), SY * (e - Y0))


ALT = ("A plot with the year from 1998 to 2028 across and the exponent k of n in a running time n^k up, from "
       "0 to 28. Two filled dots: the ECCC report of 2000 at 26, and Bezakova, Stefankovic, Vazirani and Vigoda "
       "in 2008 at 7. Two hollow dots at 2026 for the claims of two preprints that are not refereed: Chen, "
       "Vigoda and Yang at 6, and Chen, Guo, Vigoda and Yang at 3. A dashed horizontal line at 15 is marked "
       "this chapter.")


@figure("d15-jsv-times", size=(0.75 * FULL, 2.4), alt=ALT)
def draw(c):
    c.path([pp(X0, 0), pp(2029, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([pp(X0, 0), pp(X0, 29.5)], color="ink", width=style.AXIS, arrow="->")
    for y in (2000, 2010, 2020):
        c.tick(pp(y, 0), (0, 1))
        c.label(pp(y, 0), str(y), pos="below", size="scriptsize", gap=2.6)
    for e in (0, 5, 10, 15, 20, 25):
        c.tick(pp(X0, e), (1, 0))
        c.label(pp(X0, e), str(e), pos="left", size="scriptsize", gap=2.6)
    c.label(pp(2029, 0), r"\text{year}", pos="right", size="footnotesize", gap=2.0)
    c.label(pp(X0, 29.5), r"k \text{ in } n^k", pos="above", size="footnotesize", gap=2.0)
    c.segment(pp(X0, OURS), pp(2028, OURS), color="muted", width=style.CTRL, dash="dashed")
    c.label(pp(2028, OURS), r"\text{this chapter}", pos="above left", size="scriptsize", gap=2.0,
            color="muted")
    for year, e, hollow, name in POINTS:
        c.point(pp(year, e), r=1.8, hollow=hollow, color="series1")
        c.label(pp(year, e), name, pos="right" if year < 2020 else "left", size="scriptsize", gap=4.0)
