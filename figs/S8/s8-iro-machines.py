"""S8, Chapter 4, fig:iro-opening, fig:iro-one, fig:iro-two and fig:iro-table.

fig:iro-opening: Ben's cardboard box with cards 3 and 10 going in on the left and 7 and 21 coming out on the right.
fig:iro-one: (a) the machine x 4 with 5 in and 20 out; (b) the machine + 7 with 5 in and 12 out.
fig:iro-two: (a) x 2 then + 1 on 3: 3, 6, 7; (b) + 1 then x 2 on 3: 3, 4, 8.
fig:iro-table: the machine x 3 then + 1 on 1 (1, 3, 4) over its table for the inputs 1 to 5; column 1 is tinted.

Method: every number on a belt or in a table comes from run(); the code checks it against the text.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid, machine

from s8kit_iro import cardboard_box, card, check, io_table, run

BEN = [("*", 2), ("+", 1)]
check("Ben 3", run(3, BEN)[-1], 7)
check("Ben 10", run(10, BEN)[-1], 21)


ALT_IRO_OPENING = ("A closed cardboard box with a question mark on its front. On the left, under in, cards 3 and 10 "
                   "with arrows into the box. On the right, under out, arrows from the box to cards 7 and 21.")


@figure("s8-iro-opening", size=(FULL, 2.2), alt=ALT_IRO_OPENING)
def opening(c):
    kid(c)
    sl, sr = cardboard_box(c, (0, 0))
    for k, (x, y) in enumerate(((3, 7), (10, 21))):
        dy = 0.5 - k * 1.0
        check("Ben", run(x, BEN)[-1], y)
        card(c, (sl[0] - 1.9, dy), str(x))
        c.arrow((sl[0] - 1.45, dy), (sl[0] - 0.12, sl[1] + 0.05), width=0.8, color="accent")
        card(c, (sr[0] + 2.2, dy), str(y), fill="white")
        c.arrow((sr[0] + 0.42, sr[1] + 0.05), (sr[0] + 1.75, dy), width=0.8, color="accent")
    c.text((sl[0] - 1.9, 1.15), "in", size="large")
    c.text((sr[0] + 2.2, 1.15), "out", size="large")


ALT_IRO_ONE = ("Two number machines side by side, each with an arrow in on the left and an arrow out on the right. "
               "(a) The machine shows times 4: 5 goes in and 20 comes out. (b) The machine shows +7: 5 goes in and "
               "12 comes out.")


@figure("s8-iro-one", size=(FULL, 1.5), panels=2, alt=ALT_IRO_ONE)
def one(a, b):
    for cv, op, steps, cap in ((a, r"\times 4", [("*", 4)], "multiply by 4"), (b, "+ 7", [("+", 7)], "add 7")):
        kid(cv)
        vals = run(5, steps)
        machine(cv, [op], [str(v) for v in vals], w=1.3, gap=1.2)
        cv.caption = cap
    check("x4", run(5, [("*", 4)])[-1], 20)
    check("+7", run(5, [("+", 7)])[-1], 12)


ALT_IRO_TWO = ("Two rows, each with two machines joined by arrows. (a) 3 goes into a times 2 machine, 6 comes out "
               "and goes into a +1 machine, and 7 comes out. (b) 3 goes into a +1 machine, 4 comes out and goes "
               "into a times 2 machine, and 8 comes out.")


@figure("s8-iro-two", size=(FULL, 2.9), alt=ALT_IRO_TWO)
def two(c):
    kid(c)
    for k, (ops, steps, tag, want) in enumerate(((["\\times 2", "+ 1"], BEN, "(a)", 7),
                                                 (["+ 1", "\\times 2"], [("+", 1), ("*", 2)], "(b)", 8))):
        y = -k * 1.9
        vals = run(3, steps)
        check(tag, vals[-1], want)
        machine(c, ops, [str(v) for v in vals], at=(0, y), w=1.3, gap=1.25)
        c.text((-0.45, y), tag, pos="left", size="large")


ALT_IRO_TABLE = ("Top: two machines in a row, times 3 then +1; 1 goes in, 3 passes between them, and 4 comes out. "
                 "Below: a table with input 1, 2, 3, 4, 5 and output 4, 7, 10, 13, 16 under them. The column with 1 "
                 "and 4 is tinted.")


@figure("s8-iro-table", size=(FULL, 2.9), alt=ALT_IRO_TABLE)
def table(c):
    kid(c)
    steps = [("*", 3), ("+", 1)]
    vals = run(1, steps)
    machine(c, [r"\times 3", "+ 1"], [str(v) for v in vals], at=(0.6, 1.6), w=1.2, gap=1.1)
    outs = [run(n, steps)[-1] for n in range(1, 6)]
    check("outputs", outs, [4, 7, 10, 13, 16])
    io_table(c, [["input"] + [str(n) for n in range(1, 6)], ["output"] + [str(v) for v in outs]],
             at=(0.4, 0.4), w=0.85, shade=(1,))
