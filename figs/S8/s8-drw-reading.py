"""S8, Chapter 6, fig:drw-read, fig:drw-two, fig:drw-join, fig:drw-game and fig:drw-practice.

fig:drw-read: the taxi fares 2k + 3 for 0 to 8 km, with the guide for 6 km (15) and the dashed guide back
from 11 (4 km).
fig:drw-two: firm A, k + 5, and firm B, 3k + 1, for 0 to 5 km; they cross at (2, 7).
fig:drw-join: (a) the sticks 3n + 1 as separate dots; (b) the candle 20 - 2h for 0 to 10 hours, joined, with a candle.
fig:drw-game: the line of 3n + 3 with the asked points (0, 3) and (4, 15).
fig:drw-practice: (a) the line of 3n + 2; (b) the tables P (2, 4, 6, 8, 10), Q (1, 2, 4, 7, 11), R (4, 7, 10, 13, 16).

Method: every point comes from its rule; the crossing and the readings are computed and checked.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_drw import Chart, candle, check


def fare(k):
    return 2 * k + 3


ALT_DRW_READ = ("A line graph with km 0 to 8 across and fare 0 to 20 up. Dots on the line go from (0, 3) to (8, "
                "19), 2 higher for each km. A solid guide goes up from 6 km to the line and across to 15. A dashed "
                "guide goes from 11 across to the line and down to 4 km.")


@figure("s8-drw-read", size=(4.4, 3.0), alt=ALT_DRW_READ)
def read(c):
    kid(c)
    ch = Chart(c, 8, 20, ystep=2, ux=0.6, uy=0.24, xname="km", yname="fare")
    ch.rule(fare, 0, 8)
    ch.dots([(k, fare(k)) for k in range(0, 9)], r=1.8)
    check("6 km", fare(6), 15)
    check("fare 11", (11 - 3) // 2, 4)
    ch.guide(6, 15)
    ch.guide(4, 11, dash="dashed", back=True, color="ink")


ALT_DRW_TWO = ("Two lines on one grid, km 0 to 5 across and fare 0 to 16 up. Line A, k + 5, has rings from 5 to 10 "
               "and rises slowly. Line B, 3k + 1, has filled dots from 1 to 16 and rises steeply. They cross at the "
               "point labelled (2, 7).")


@figure("s8-drw-two", size=(4.0, 3.0), alt=ALT_DRW_TWO)
def two(c):
    kid(c)
    A = lambda k: k + 5
    B = lambda k: 3 * k + 1
    cross = [k for k in range(0, 6) if A(k) == B(k)]
    check("crossing", cross, [2])
    ch = Chart(c, 5, 16, ystep=2, ux=0.8, uy=0.3, xname="km", yname="fare")
    ch.rule(A, 0, 5, color="ink", width=1.0)
    ch.rule(B, 0, 5, color="accent", width=1.2)
    ch.rings([(k, A(k)) for k in range(0, 6)], r=2.0)
    ch.dots([(k, B(k)) for k in range(0, 6)], r=2.0)
    c.label(ch.P(5, A(5)), r"\text{A: } k + 5", pos="right", size="normalsize", gap=4)
    c.label(ch.P(5, B(5)), r"\text{B: } 3k + 1", pos="right", size="normalsize", color="accent", gap=4)
    c.label(ch.P(2, 7), "(2, 7)", pos="above left", size="normalsize", gap=4)


ALT_DRW_JOIN = ("(a) A grid with squares 1 to 5 across and sticks up: five separate dots at 4, 7, 10, 13 and 16, "
                "not joined. (b) A grid with hours 0 to 10 across and cm 0 to 20 up: dots from 20 down to 0, 2 "
                "lower each hour, joined by a line. Beside it, two candles, 20 cm and 10 cm tall, labelled 0 h and "
                "5 h.")


@figure("s8-drw-join", size=(FULL, 2.5), panels=2, alt=ALT_DRW_JOIN)
def join(a, b):
    kid(a)
    ch = Chart(a, 5, 16, ystep=2, ux=0.6, uy=0.24, xname="squares", yname="sticks")
    ch.dots([(n, 3 * n + 1) for n in range(1, 6)])
    a.caption = "leave the points apart"
    kid(b)
    H = lambda h: 20 - 2 * h
    check("burnt", H(10), 0)
    ch = Chart(b, 10, 20, ystep=2, ux=0.3, uy=0.24, xname="hours", yname="cm", every=2)
    ch.rule(H, 0, 10)
    ch.dots([(h, H(h)) for h in range(0, 11)], r=1.6)
    candle(b, (ch.P(10, 0)[0] + 0.9, 0), H(0) * 0.24 * 0.5)
    candle(b, (ch.P(10, 0)[0] + 1.5, 0), H(5) * 0.24 * 0.5)
    b.text((ch.P(10, 0)[0] + 1.2, -0.45), "0 h and 5 h", size="scriptsize")
    b.caption = "join the points"


ALT_DRW_GAME = ("A grid with 0 to 6 across and 0 to 20 up. A straight line starts at a dot on the line going up, "
                "labelled 3, and climbs to the right. A second dot on it is labelled (4, 15), with dashed guides "
                "down to 4 and across to 15.")


@figure("s8-drw-game", size=(3.6, 3.0), alt=ALT_DRW_GAME)
def game(c):
    kid(c)
    f = lambda n: 3 * n + 3
    check("asked", f(4), 15)
    ch = Chart(c, 6, 20, ystep=2, ux=0.6, uy=0.24)
    ch.rule(f, 0, 6)
    ch.dots([(0, 3), (4, 15)], r=2.4)
    ch.guide(4, 15, dash="dashed", color="ink")
    c.label(ch.P(0, 3), "3", pos="below right", size="normalsize", color="accent", gap=4)
    c.label(ch.P(4, 15), "(4, 15)", pos="below right", size="normalsize", color="accent", gap=4)


ALT_DRW_PRACTICE = ("(a) A grid with input 0 to 6 and output 0 to 20: a line through dots at 2, 5, 8, 11, 14, 17 "
                    "and 20. (b) A grid with input 1 to 5: P is filled purple dots at 2, 4, 6, 8, 10; Q is rings at "
                    "1, 2, 4, 7, 11; R is small black dots at 4, 7, 10, 13, 16.")


@figure("s8-drw-practice", size=(FULL, 2.7), panels=2, alt=ALT_DRW_PRACTICE)
def practice(a, b):
    kid(a)
    f = lambda n: 3 * n + 2
    check("(a)", [f(2), f(5)], [8, 17])
    ch = Chart(a, 6, 20, ystep=2, ux=0.6, uy=0.24, xname="input", yname="output")
    ch.rule(f, 0, 6)
    ch.dots([(n, f(n)) for n in range(0, 7)], r=1.8)
    a.caption = "a rule"
    kid(b)
    ch = Chart(b, 5, 16, ystep=2, ux=0.75, uy=0.26, xname="input", yname="output")
    P = [2 * n for n in range(1, 6)]
    Q = [1 + n * (n - 1) // 2 for n in range(1, 6)]
    R = [3 * n + 1 for n in range(1, 6)]
    for n in range(5):
        check("no two points meet", len({P[n], Q[n], R[n]}), 3)
    check("tables", (P, Q, R), ([2, 4, 6, 8, 10], [1, 2, 4, 7, 11], [4, 7, 10, 13, 16]))
    ch.dots([(n, P[n - 1]) for n in range(1, 6)])
    ch.rings([(n, Q[n - 1]) for n in range(1, 6)])
    ch.dots([(n, R[n - 1]) for n in range(1, 6)], color="ink", r=1.7)
    b.label(ch.P(5, 10), "P", pos="below right", size="normalsize", color="accent", gap=4)
    b.label(ch.P(5, 11), "Q", pos="above right", size="normalsize", gap=4)
    b.label(ch.P(5, 16), "R", pos="right", size="normalsize", gap=4)
    b.caption = "three tables"
