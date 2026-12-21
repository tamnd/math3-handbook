"""T4, Chapter 12, fig:bsdm-known.

What is proved about the Birch and Swinnerton-Dyer conjecture, as a table with one row per analytic rank. For
r_an = 0 the rank is 0 (Coates-Wiles in 1977 for curves with complex multiplication) and, in general, the rank is 0
and Sha is finite (Gross-Zagier and Kolyvagin). For r_an = 1 the rank is 1 and Sha is finite (Gross-Zagier and
Kolyvagin). For r_an >= 2 the weak form is checked for single curves such as 389a and 5077a, and finiteness of Sha
is unknown for every curve.

The method: a table, with no data. The script checks that the rows are in the order of the analytic rank, that the
two proved rows are shaded and the open row is not, and that the columns fill the frame without gaps.
"""

from mhb.figlib import FULL, figure

COLS = [0.0, 2.4, 6.6, 9.2, 16.0]
HEAD = [r"$r_{\mathrm{an}}$", "rank", "Ш", "proved by"]
ROWS = [
    (r"$0$", ["0"], ["finite"], ["Gross-Zagier and Kolyvagin;", "rank only: Coates-Wiles (1977), CM"], True),
    (r"$1$", ["1"], ["finite"], ["Gross-Zagier and Kolyvagin"], True),
    (r"$\ge 2$", [r"equal to $r_{\mathrm{an}}$ for", "single curves: 389a, 5077a"], ["unknown"],
     ["numerical checks;", "open in general"], False),
]
RH = [1.3, 1.0, 1.3]
assert len(HEAD) == len(COLS) - 1 and len(ROWS) == len(RH) == 3
assert [r[4] for r in ROWS] == [True, True, False]
assert all(a < b for a, b in zip(COLS, COLS[1:]))

ALT = ("A table with four columns: analytic rank, rank, Sha, proved by. Row r_an = 0, shaded: rank 0, Sha finite, "
       "proved by Gross-Zagier and Kolyvagin; the rank only by Coates-Wiles in 1977 for curves with complex "
       "multiplication. Row r_an = 1, shaded: rank 1, Sha finite, proved by Gross-Zagier and Kolyvagin. Row r_an "
       "at least 2, not shaded: the rank equals r_an only for single curves such as 389a and 5077a, Sha unknown, "
       "open in general.")


def cell(c, x0, x1, ym, lines, size="footnotesize"):
    n = len(lines)
    for k, words in enumerate(lines):
        c.text(((x0 + x1) / 2, ym + 0.42 * ((n - 1) / 2 - k)), words, pos="center", size=size)


@figure("t4-bsdm-known", size=(FULL, 2.0), aspect="auto", alt=ALT)
def known(c):
    total = sum(RH)
    c.view(-0.1, 16.1, -total - 0.15, 1.05)
    cell(c, COLS[0], COLS[1], 0.5, [HEAD[0]])
    for i in range(1, 4):
        cell(c, COLS[i], COLS[i + 1], 0.5, [HEAD[i]])
    c.segment((0, 0), (16, 0), color="ink", width=0.6)
    y = 0.0
    for (r, rank, sha, who, proved), h in zip(ROWS, RH):
        if proved:
            c.region([(0, y), (16, y), (16, y - h), (0, y - h)], color="series1", k=0.88)
        ym = y - h / 2
        cell(c, COLS[0], COLS[1], ym, [r])
        cell(c, COLS[1], COLS[2], ym, rank)
        cell(c, COLS[2], COLS[3], ym, sha)
        cell(c, COLS[3], COLS[4], ym, who)
        y -= h
        c.segment((0, y), (16, y), color="muted", width=0.4)
    for x in COLS[1:-1]:
        c.segment((x, 1.0), (x, y), color="light", width=0.4)
