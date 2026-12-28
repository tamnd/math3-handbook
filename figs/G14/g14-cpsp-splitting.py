"""G14, Chapter 3, fig:cpsp-splitting. The function m -> h^0(E(m)) for the splitting types (0, 0) and (2, -2).

The program checks where the functions agree and that the second differences count the numbers a_i.
"""

from mhb.figlib import FULL, figure

LOW, HIGH = -4, 3
TYPES = ((0, 0), (2, -2))


def h(a, m):
    return sum(max(0, x + m + 1) for x in a)


for a in TYPES:
    for m in range(-10, 11):
        assert h(a, m) - 2 * h(a, m - 1) + h(a, m - 2) == sum(1 for x in a if x == -m)
assert [m for m in range(-10, 11) if h(TYPES[0], m) != h(TYPES[1], m)] == [-2, -1, 0]
S = 0.55

ALT = ("Two broken lines over m from -4 to 3. The line for the type (0, 0) is 0 up to m = -1 and then goes through 2, "
       "4, 6, 8. The line for the type (2, -2) is 0 up to m = -3, goes through 1, 2, 3, 4 at m = -2 to 1, and "
       "then through 6 and 8.")


@figure("g14-cpsp-splitting", size=(FULL, 2.7), alt=ALT)
def splitting(c):
    for y in range(2, 9, 2):
        c.segment((LOW - 0.3, S * y), (HIGH + 0.3, S * y), color="light", width=0.5)
        c.label((LOW - 0.5, S * y), str(y), pos="left", size="footnotesize", color="muted")
    c.segment((LOW - 0.3, 0), (HIGH + 0.3, 0), color="muted", width=0.7)
    c.label((LOW - 0.5, 0), "0", pos="left", size="footnotesize", color="muted")
    for a, color, hollow, r in ((TYPES[1], "series2", True, 3.4), (TYPES[0], "series1", False, 2.0)):
        pts = [(m, S * h(a, m)) for m in range(LOW, HIGH + 1)]
        c.path(pts, color=color, width=1.3)
        for q in pts:
            c.point(q, color=color, hollow=hollow, r=r)
    for m in range(LOW, HIGH + 1):
        c.label((m, -0.25), str(m), pos="below", size="footnotesize")
    c.label((HIGH + 0.35, -0.3), "m", pos="below right", size="small")
    c.label((0.1, S * 1.55), "(0, 0)", pos="right", color="series1", size="small")
    c.label((-1.6, S * 2.35), "(2, -2)", pos="above", color="series2", size="small")
