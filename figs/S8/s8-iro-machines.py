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


@figure("s8-iro-opening", size=(FULL, 2.2))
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


@figure("s8-iro-one", size=(FULL, 1.5), panels=2)
def one(a, b):
    for cv, op, steps, cap in ((a, r"\times 4", [("*", 4)], "multiply by 4"), (b, "+ 7", [("+", 7)], "add 7")):
        kid(cv)
        vals = run(5, steps)
        machine(cv, [op], [str(v) for v in vals], w=1.3, gap=1.2)
        cv.caption = cap
    check("x4", run(5, [("*", 4)])[-1], 20)
    check("+7", run(5, [("+", 7)])[-1], 12)


@figure("s8-iro-two", size=(FULL, 2.9))
def two(c):
    kid(c)
    for k, (ops, steps, tag, want) in enumerate(((["\\times 2", "+ 1"], BEN, "(a)", 7),
                                                 (["+ 1", "\\times 2"], [("+", 1), ("*", 2)], "(b)", 8))):
        y = -k * 1.9
        vals = run(3, steps)
        check(tag, vals[-1], want)
        machine(c, ops, [str(v) for v in vals], at=(0, y), w=1.3, gap=1.25)
        c.text((-0.45, y), tag, pos="left", size="large")


@figure("s8-iro-table", size=(FULL, 2.9))
def table(c):
    kid(c)
    steps = [("*", 3), ("+", 1)]
    vals = run(1, steps)
    machine(c, [r"\times 3", "+ 1"], [str(v) for v in vals], at=(0.6, 1.6), w=1.2, gap=1.1)
    outs = [run(n, steps)[-1] for n in range(1, 6)]
    check("outputs", outs, [4, 7, 10, 13, 16])
    io_table(c, [["input"] + [str(n) for n in range(1, 6)], ["output"] + [str(v) for v in outs]],
             at=(0.4, 0.4), w=0.85, shade=(1,))
