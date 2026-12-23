"""S8, Chapter 4, fig:iro-find, fig:iro-back, fig:iro-taxi, fig:iro-game and fig:iro-practice.

fig:iro-find: the table of x 4 then + 1 for the inputs 1 to 5, with hops +1 over the inputs and +4 under the outputs.
fig:iro-back: the machine x 3 then + 1 forwards (10, 30, 31), and under it the dashed machines - 1 and / 3 that work
from right to left (31, 30, 10).
fig:iro-taxi: a taxi on a road with posts at 0 to 5 km, and the table of the fares 2 k + 3 for 1 to 5 km.
fig:iro-game: a round of "Guess my rule": a hidden rule card and the table 1, 2, 5, 10 with 4, 7, 16 and a box to fill.
fig:iro-practice: (a) + 5 then x 2 with 4 in; (b) the table of x 4 then - 1 with the outputs for 4 and 10 missing;
(c) x 2, + 3, x 10 with 4 in.

Method: every number comes from run(); the code checks the rules of the text and of the answers.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid, machine, road

from s8kit_iro import back_row, card, check, hops, io_table, run, taxi

FIND = [("*", 4), ("+", 1)]
KIM = [("*", 3), ("+", 1)]
FARE = [("*", 2), ("+", 3)]
GAME = [("*", 3), ("+", 1)]


ALT_IRO_FIND = ("A table with input 1 to 5 and output 5, 9, 13, 17 and 21. Arcs marked +1 above join each input to "
                "the next, and arcs marked +4 below join each output to the next. On the right: times 4, then +1.")


@figure("s8-iro-find", size=(FULL, 2.4), alt=ALT_IRO_FIND)
def find(c):
    kid(c)
    outs = [run(n, FIND)[-1] for n in range(1, 6)]
    check("find", outs, [5, 9, 13, 17, 21])
    h = 0.7
    mids = io_table(c, [["input"] + [str(n) for n in range(1, 6)], ["output"] + [str(v) for v in outs]],
                    at=(0, 0), w=1.0, h=h)
    hops(c, mids, 0.02, ["+1"] * 4, up=True, color="muted")
    hops(c, mids, -2 * h - 0.02, ["+4"] * 4, up=False)
    c.label((mids[-1] + 0.95, -h), r"\times 4,\ \text{then} + 1", pos="right", size="large", color="accent")


ALT_IRO_BACK = ("Top row, forwards: 10 goes into a times 3 machine, 30 comes out into a +1 machine, and 31 comes "
                "out. Bottom row, backwards, with dashed machines and arrows going right to left: 31 goes into a "
                "minus 1 machine, 30 comes out into a divide by 3 machine, and 10 comes out.")


@figure("s8-iro-back", size=(FULL, 3.0), alt=ALT_IRO_BACK)
def back(c):
    kid(c)
    vals = run(10, KIM)
    check("forwards", vals, [10, 30, 31])
    w, gap = 1.3, 1.25
    machine(c, [r"\times 3", "+ 1"], [str(v) for v in vals], at=(0, 0), w=w, gap=gap)
    xs = [gap + w / 2, 2 * gap + 1.5 * w]
    undo = run(31, [("-", 1), ("/", 3)])
    check("backwards", undo, [31, 30, 10])
    back_row(c, [r"\div 3", "- 1"], [str(v) for v in undo], y=-1.9, xs_box=xs, w=w)
    c.text((-0.35, 0), "forwards", pos="left", size="normalsize")
    c.text((-0.35, -1.9), "backwards", pos="left", size="normalsize")


ALT_IRO_TAXI = ("Top: a taxi on a road, with posts at 0 km to 5 km. Below: a table with km 1, 2, 3, 4, 5 and the "
                "fare 5, 7, 9, 11, 13 under them. On the right: times 2, then +3.")


@figure("s8-iro-taxi", size=(FULL, 3.0), alt=ALT_IRO_TAXI)
def fares(c):
    kid(c)
    u = 1.0
    road(c, -0.6, 5 * u + 0.6, y=1.6, width=0.55)
    for k in range(6):
        x = k * u
        c.segment((x, 1.3), (x, 1.05), color="ink", width=0.8)
        c.text((x, 1.0), f"{k} km", pos="below", size="normalsize")
    taxi(c, (0.3, 1.6), s=1.3)
    fares = [run(k, FARE)[-1] for k in range(1, 6)]
    check("fares", fares, [5, 7, 9, 11, 13])
    check("4 km", run(4, FARE)[-1], 11)
    check("10 km", run(10, FARE)[-1], 23)
    check("fare 19", run(19, [("-", 3), ("/", 2)])[-1], 8)
    io_table(c, [["km"] + [str(k) for k in range(1, 6)], ["fare"] + [str(v) for v in fares]],
             at=(-0.6, 0.45), w=0.95, head=1.6)
    c.label((-0.6 + 1.6 + 5 * 0.95 + 0.2, -0.25), r"\times 2,\ \text{then} + 3", pos="right", size="large",
            color="accent")


ALT_IRO_GAME = ("Left: a face-down card labelled my rule, with a question mark. Right: a table with input 1, 2, 5 "
                "and 10, and output 4, 7 and 16 under the first three. Under 10 is an empty dashed box.")


@figure("s8-iro-game", size=(FULL, 2.3), alt=ALT_IRO_GAME)
def game(c):
    kid(c)
    ins = [1, 2, 5, 10]
    outs = [run(n, GAME)[-1] for n in ins]
    check("game", outs, [4, 7, 16, 31])
    io_table(c, [["input"] + [str(n) for n in ins], ["output"] + [str(v) for v in outs[:3]] + [""]],
             at=(2.3, 0.7), w=0.95, blank=((1, 4),))
    # the hidden rule: a folded card with a question mark
    c.polygon([(0, -0.6), (1.6, -0.6), (1.6, 0.6), (0, 0.6)], color="ink", width=0.8, fill=tint("accent", 0.6))
    c.polygon([(1.35, 0.6), (1.6, 0.6), (1.6, 0.35)], color="ink", width=0.5, fill="white")
    c.text((0.8, 0.3), "my rule", size="normalsize")
    c.label((0.75, -0.15), "?", pos="center", size="Huge")


ALT_IRO_PRACTICE = ("(a) 4 goes into a +5 machine, then a times 2 machine, and a question mark comes out. (b) A "
                    "table with input 1, 2, 3, 4, 10 and output 3, 7, 11, then two empty dashed boxes under 4 and "
                    "10. (c) 4 goes through three machines, times 2, +3 and times 10, and a question mark comes "
                    "out.")


@figure("s8-iro-practice", size=(FULL, 3.6), alt=ALT_IRO_PRACTICE)
def practice(c):
    kid(c)
    # (a)
    check("(a)", run(4, [("+", 5), ("*", 2)]), [4, 9, 18])
    machine(c, ["+ 5", r"\times 2"], ["4", "", "?"], at=(0.4, 1.9), w=1.1, gap=0.9)
    c.text((0, 1.9), "(a)", pos="left", size="large")
    # (b)
    outs = [run(n, [("*", 4), ("-", 1)])[-1] for n in (1, 2, 3, 4, 10)]
    check("(b)", outs, [3, 7, 11, 15, 39])
    io_table(c, [["input", "1", "2", "3", "4", "10"], ["output"] + [str(v) for v in outs[:3]] + ["", ""]],
             at=(6.6, 2.55), w=0.75, head=1.45, blank=((1, 4), (1, 5)))
    c.text((6.4, 1.9), "(b)", pos="left", size="large")
    # (c)
    vals = run(4, [("*", 2), ("+", 3), ("*", 10)])
    check("(c)", vals, [4, 8, 11, 110])
    check("(c) back", run(230, [("/", 10), ("-", 3), ("/", 2)])[-1], 10)
    machine(c, [r"\times 2", "+ 3", r"\times 10"], ["4", "", "", "?"], at=(0.4, 0), w=1.1, gap=0.9)
    c.text((0, 0), "(c)", pos="left", size="large")
