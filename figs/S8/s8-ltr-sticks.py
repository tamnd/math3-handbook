"""S8, Chapter 3, fig:ltr-opening, fig:ltr-words and fig:ltr-practice.

fig:ltr-opening: a row of lolly-stick squares: 4 squares, a gap with dots, 2 more squares, and a brace for
"100 squares".
fig:ltr-words: rows of 1, 2 and 3 squares, each with Ben's sum 1 x 3 + 1 = 4, 2 x 3 + 1 = 7, 3 x 3 + 1 = 10.
fig:ltr-practice: (a) rows of 1, 2 and 3 triangles of sticks (3, 5, 7 sticks); (b) gardens of 1, 2 and 3 flower
beds with a border of paving stones (8, 10, 12 stones).

Method: the kit gives back the counts that it draws; the code checks them against 3 n + 1, 2 n + 1 and 2 n + 6.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_ltr import check, garden, stick_squares, stick_triangles

S = 0.6


ALT_LTR_OPENING = ("A row of squares made of lolly sticks: 4 squares, then three dots for a gap, then 2 more "
                   "squares. A brace under the whole row says 100 squares, and sticks with a question mark is "
                   "written on the right.")


@figure("s8-ltr-opening", size=(FULL, 1.5), alt=ALT_LTR_OPENING)
def opening(c):
    kid(c)
    stick_squares(c, 4, at=(0, 0), s=S)
    x = 4 * S + 0.25
    for j in range(3):
        c.point((x + 0.2 + j * 0.25, S / 2), r=1.4)
    x2 = x + 1.15
    stick_squares(c, 2, at=(x2, 0), s=S)
    c.brace((x2 + 2 * S, -0.12), (0, -0.12), "", amplitude=5)
    c.text(((x2 + 2 * S) / 2, -0.45), "100 squares", pos="below", size="normalsize")
    c.text((x2 + 2 * S + 0.3, S / 2), "sticks?", pos="right", size="normalsize")


ALT_LTR_WORDS = ("Three rows of stick squares, one above the other, with 1, 2 and 3 squares. Beside them: 1 times 3 "
                 "+ 1 = 4, 2 times 3 + 1 = 7 and 3 times 3 + 1 = 10.")


@figure("s8-ltr-words", size=(FULL, 2.9), alt=ALT_LTR_WORDS)
def words(c):
    kid(c)
    for k, n in enumerate((1, 2, 3)):
        y = -k * 1.0
        got = stick_squares(c, n, at=(0, y), s=S)
        check(f"sticks of {n} squares", got, n * 3 + 1)
        c.label((2.4, y + S / 2), rf"{n} \times 3 + 1 = {got}", pos="right", size="large")


ALT_LTR_PRACTICE = ("(a) Rows of 1, 2 and 3 triangles made of sticks, pointing up and down in turn, with neighbours "
                    "sharing a stick. (b) Gardens labelled 1 bed, 2 beds and 3 beds: a row of dark beds in the "
                    "middle, with one ring of light paving stones all round. The gardens are 3, 4 and 5 squares "
                    "long and 3 squares high.")


@figure("s8-ltr-practice", size=(FULL, 2.6), alt=ALT_LTR_PRACTICE)
def practice(c):
    kid(c)
    c.text((-0.35, 1.75), "(a)", pos="center", size="normalsize")
    x = 0.0
    for n in (1, 2, 3):
        got = stick_triangles(c, n, at=(x, 1.45), s=S)
        check(f"triangles {n}", got, 2 * n + 1)
        x += (n + 1) * S / 2 + 1.0
    c.text((-0.35, 0.45), "(b)", pos="center", size="normalsize")
    x = 0.0
    for n in (1, 2, 3):
        got = garden(c, n, at=(x, 0), s=0.3)
        check(f"garden {n}", got, 2 * n + 6)
        c.text((x + (n + 2) * 0.15, -0.08), f"{n} bed" + ("s" if n > 1 else ""), pos="below", size="normalsize")
        x += (n + 2) * 0.3 + 0.55
