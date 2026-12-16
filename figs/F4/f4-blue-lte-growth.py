"""F4, Chapter 10, fig:blue-lte-growth. The size of the Liquid Tensor Experiment during the work.

The data: the lines of all .lean files of the repository github.com/leanprover-community/lean-liquid at the last
commit of each month, from December 2020 to August 2022, counted from a clone with git ls-tree and git show on
server3 in December 2026. Comments and blank lines are counted too. The marks are the proof of Theorem 9.4 on 28 May
2021 and the end of the project on 14 July 2022 [leanliquid2022, commelin2022].
"""

from mhb.figlib import FULL, figure, style

LINES = [3044, 5784, 9381, 15650, 20281, 26951, 22837, 23236, 24194, 29900, 31823, 36018, 34889, 42400, 51753,
         55800, 64906, 74868, 84933, 95797, 98219]
MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb",
          "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
assert len(LINES) == len(MONTHS) == 21
assert 4000 < LINES[5] - LINES[6] < 4200 and 95000 < LINES[-1] < 100000
MARKS = {5: "Theorem 9.4, 28 May 2021", 19: "complete, 14 July 2022"}

ALT = ("A bar chart of 21 months from December 2020 to August 2022, with thousands of lines up to 100. The bars grow "
       "from 3 in December 2020 to 27 in May 2021, drop to 23 in June, grow slowly to 36 by November 2021, and then "
       "fast to 98 in August 2022. A mark at May 2021 says Theorem 9.4, and a mark at July 2022 says complete.")


@figure("f4-blue-lte-growth", size=(FULL, 2.3), aspect="auto", alt=ALT)
def growth(c):
    c.axes(-0.8, 20.8, 0, 100, xlabel="", ylabel="", xticks=(), yticks=[0, 25, 50, 75, 100], grid=True,
           origin=(-0.8, 0), over=0.4, zero="")
    c.text((-0.5, 108), "thousands of lines", pos="right", size="footnotesize")
    for i, n in enumerate(LINES):
        h = n / 1000
        c.polygon([(i - 0.35, 0), (i + 0.35, 0), (i + 0.35, h), (i - 0.35, h)], color="series1",
                  fill="series1", width=style.GRID)
        if i % 3 == 0:
            c.text((i, -4), MONTHS[i], pos="below", size="scriptsize")
    for x, year in ((0, "2020"), (6.5, "2021"), (16.5, "2022")):
        c.text((x, -15), year, pos="below", size="scriptsize", color="muted")
    for x in (0.5, 12.5):
        c.segment((x, -2), (x, -22), color="light", width=style.GRID)
    for i, words in MARKS.items():
        top = LINES[i] / 1000
        c.segment((i, top + 3), (i, top + 22), color="ink", width=style.CTRL, dash="dashed")
        c.text((i + 0.2, top + 20), words, pos="left" if i > 10 else "right", size="scriptsize")
