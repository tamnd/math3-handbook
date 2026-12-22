"""S8, Chapter 10, fig:chc-tally, fig:chc-table, fig:chc-race and fig:chc-practice.

fig:chc-tally: Sam rolls a die 60 times: 1 came 9 times, 2 came 11, 3 came 10, 4 came 8, 5 came 12 and 6 came 10. A
bar graph, with a dashed line at 10, the count that the chance 1 in 6 suggests.
fig:chc-table: the 36 ways two dice can fall, with their sums; the 6 ways to make 7 are filled.
fig:chc-race: the race of the sums after some rolls: 11 lanes for the sums 2 to 12, 5 steps to the finish.
fig:chc-practice: (a) a spinner of 8 equal parts: 4 blue, 2 red, 1 orange and 1 green; (b) a bag of 4 red, 6 blue and
2 green counters.

Method: the table counts its own sums, and check() tests the counts that the text quotes.
"""
from mhb.figlib import FULL, figure, style
from mhb.figlib.school import kid

from s8kit_chc import FILL, bag, check, spinner, sums

ROLLS = [9, 11, 10, 8, 12, 10]


ALT_CHC_TALLY = ("A bar graph. Across: the number on the die, 1 to 6. Up: times, from 0 to 14. The bars are 9, 11, "
                 "10, 8, 12 and 10 high, with the number written in each bar. A red dashed line runs across at 10.")


@figure("s8-chc-tally", size=(3.6, 2.0), alt=ALT_CHC_TALLY)
def tally_graph(c):
    kid(c, "normalsize")
    check("rolls", sum(ROLLS), 60)
    uy, w, gap = 0.12, 0.45, 0.3
    top = 14
    right = gap + 6 * (w + gap)
    for v in range(0, top + 1, 2):
        if v:
            c.path([(0, v * uy), (right, v * uy)], color="light", width=style.GRID, layer=0)
        c.label((0, v * uy), str(v), pos="left", size="footnotesize", gap=1.6)
    c.path([(0, 0), (0, top * uy + 0.2)], color="ink", width=style.AXIS)
    c.path([(0, 0), (right, 0)], color="ink", width=style.AXIS)
    for i, n in enumerate(ROLLS):
        x = gap + i * (w + gap)
        c.polygon([(x, 0), (x + w, 0), (x + w, n * uy), (x, n * uy)], color="ink", width=0.5, fill=FILL["blue"])
        c.label((x + w / 2, 0), str(i + 1), pos="below", size="footnotesize", gap=2)
        # the count sits in the middle of its bar, clear of the dashed line at 10
        c.label((x + w / 2, n * uy / 2), str(n), pos="center", size="scriptsize")
    c.path([(0, 10 * uy), (right, 10 * uy)], color="series5", width=0.9, dash="dashed")
    c.text((right, 10 * uy), "10", pos="right", size="footnotesize", color="series5")
    c.text((right / 2, -0.3), "the number on the die", pos="below", size="footnotesize")
    c.text((-0.3, top * uy + 0.25), "times", pos="above", size="footnotesize")


ALT_CHC_TABLE = ("An addition table: the first die, 1 to 6, down the left, and the second die, 1 to 6, across the "
                 "top. Each cell holds the sum, from 2 at the top left to 12 at the bottom right. The six cells "
                 "with 7 lie on a slant from the top right to the bottom left and are filled blue.")


@figure("s8-chc-table", size=(2.9, 2.9), alt=ALT_CHC_TABLE)
def table(c):
    kid(c, "normalsize")
    count = sums(c, u=0.42, marked=(7,), size="footnotesize")
    check("ways", sum(count.values()), 36)
    check("seven", count[7], 6)
    check("two", count[2], 1)
    check("twelve", count[12], 1)
    c.text((3 * 0.42, 0.42 + 0.15), "second die", pos="above", size="footnotesize")
    c.text((-0.42 - 0.1, -3 * 0.42), "first die", pos="left", size="footnotesize")


STEPS = {2: 0, 3: 1, 4: 1, 5: 2, 6: 3, 7: 4, 8: 3, 9: 2, 10: 1, 11: 1, 12: 0}


ALT_CHC_RACE = ("A race grid with 11 rows for the sums 2 to 12, 5 columns, and a red finish line on the right. A "
                "counter marks each horse: 3, 4, 10 and 11 in column 1, 5 and 9 in column 2, 6 and 8 in column 3, "
                "and 7 in column 4. Rows 2 and 12 have no counter.")


@figure("s8-chc-race", size=(4.0, 2.9), alt=ALT_CHC_RACE)
def race(c):
    kid(c, "normalsize")
    u, n = 0.27, 5
    for k, s in enumerate(range(2, 13)):
        y = -k * u
        c.label((-0.1, y + u / 2), str(s), pos="left", size="footnotesize")
        for j in range(n):
            x = j * 2 * u
            c.polygon([(x, y), (x + 2 * u, y), (x + 2 * u, y + u), (x, y + u)], color="ink", width=0.4,
                      fill="white")
        if STEPS[s]:
            x = (STEPS[s] - 0.5) * 2 * u
            c.circle((x, y + u / 2), 0.38 * u, color="ink", width=0.5, fill=FILL["orange"])
    fx = n * 2 * u
    c.path([(fx, u + 0.1), (fx, -10 * u - 0.1)], color="series5", width=2.0)
    c.text((fx, u + 0.1), "finish", pos="above", size="footnotesize", color="series5")
    c.text((-0.45, u + 0.1), "sum", pos="above", size="footnotesize")
    check("leader", max(STEPS, key=STEPS.get), 7)


ALT_CHC_PRACTICE = ("(a) A spinner of 8 equal slices, with an arrow pointing into the green slice. Going round from "
                    "the top: blue, red, blue, orange, blue, red, blue, green. (b) A bag with two rows of counters: "
                    "on top 4 red and 2 blue, below 4 blue and 2 green.")


@figure("s8-chc-practice", size=(FULL, 1.9), panels=2, alt=ALT_CHC_PRACTICE)
def practice(a, b):
    cols = ["blue", "red", "blue", "orange", "blue", "red", "blue", "green"]
    check("blue", cols.count("blue"), 4)
    kid(a, "normalsize")
    spinner(a, [1] * 8, cols, r=0.95, arrow=110)
    a.caption = "a spinner of 8 equal parts"
    kid(b, "normalsize")
    bag(b, ["red"] * 4 + ["blue"] * 6 + ["green"] * 2, w=1.9, h=1.6, cols=6)
    b.caption = "4 red, 6 blue and 2 green"
