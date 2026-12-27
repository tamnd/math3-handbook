"""F8 Chapter 8, fig:omty-ehrenfeucht. The three countable models of Ehrenfeucht's theory as three lines.

Top line M_a: the constants c_i at x = 1.2 i, up through the whole line. Middle line M_b: the constants at
x = 6 (1 - 2^-i), with a gap at x = 6 and the line going on to the right of it. Bottom line M_c: the same constants
with a least upper bound s at x = 6. The program checks that the constants go up on each line, that on the lower
lines they stay below 6 and come within 0.2 of it, and that the top line has its constants spread to the end.
"""

from mhb.figlib import FULL, figure

N = 7
TOP = [1.2 * i for i in range(N)]
LOW = [6 * (1 - 2 ** -i) for i in range(N)]
END = 9.0
LIM = 6.0
Y = {"a": 1.6, "b": 0.8, "c": 0.0}

assert all(a < b for a, b in zip(TOP, TOP[1:])) and TOP[-1] > 0.75 * END
assert all(a < b < LIM for a, b in zip(LOW, LOW[1:])) and LIM - LOW[-1] < 0.2

ALT = ("Three horizontal lines. On the top line, M a, the constants c0, c1, c2 and more are evenly spaced up to the "
       "right end. On the middle line, M b, the constants get closer and closer to a gap, and the line goes on after "
       "the gap. On the bottom line, M c, the constants get closer to a colored point s, their least upper bound.")


@figure("f8-omty-ehrenfeucht", size=(FULL * 0.9, 1.4), alt=ALT)
def ehrenfeucht(c):
    for key, y in Y.items():
        c.label((-0.5, y), rf"\mathfrak{{M}}_{key}", pos="left", size="footnotesize", gap=2)
    y = Y["a"]
    c.segment((-0.3, y), (END, y), color="muted", width=0.6, arrow="->")
    for i, x in enumerate(TOP):
        c.point((x, y), r=1.6)
        if i < 3:
            c.label((x, y), f"c_{i}", pos="above", size="scriptsize", gap=3)
    for key in ("b", "c"):
        y = Y[key]
        if key == "b":
            c.segment((-0.3, y), (LIM - 0.08, y), color="muted", width=0.6)
            c.segment((LIM + 0.08, y), (END, y), color="muted", width=0.6, arrow="->")
            c.point((LIM, y), r=1.6, hollow=True, color="muted")
            c.text((LIM, y), "gap", pos="below", size="scriptsize", gap=3)
        else:
            c.segment((-0.3, y), (END, y), color="muted", width=0.6, arrow="->")
            c.point((LIM, y), r=2.2, color="accent")
            c.label((LIM, y), "s", pos="below", size="scriptsize", gap=3)
        for i, x in enumerate(LOW):
            c.point((x, y), r=1.4)
            if i < 3:
                c.label((x, y), f"c_{i}", pos="above", size="scriptsize", gap=3)
