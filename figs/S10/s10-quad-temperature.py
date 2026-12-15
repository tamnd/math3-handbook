"""S10, Chapter 11, fig:quad-temperature. The temperature on a winter day, measured every 3 hours: the time across
(one grid unit is 3 hours) and the temperature up (one grid unit is 1 degree). The points below the time axis are
the times when it was below 0."""

from mhb.figlib import FULL, figure

DATA = [(0, -4), (3, -6), (6, -5), (9, -1), (12, 3), (15, 4), (18, 1), (21, -2)]
UX, UY = 0.55, 0.27          # the canvas length of 3 hours and of 1 degree
T0, T1 = -7, 5


@figure("s10-quad-temperature", size=(FULL * 0.85, 3.2), alt="A graph with the time in hours across, from 0 to 21 in steps of 3, and the temperature in degrees up, from -7 to 5. Eight points joined by straight lines: (0, -4), (3, -6), (6, -5), (9, -1), (12, 3), (15, 4), (18, 1) and (21, -2). The line crosses the time axis between 9 and 12 hours and again between 18 and 21 hours.")
def temperature(c):
    X = lambda h: h / 3 * UX
    Y = lambda t: t * UY
    for k in range(0, 8):
        c.path([(X(3 * k), Y(T0)), (X(3 * k), Y(T1))], color="light", width=0.4)
    for t in range(T0, T1 + 1):
        c.path([(X(0), Y(t)), (X(21), Y(t))], color="light", width=0.4)
    c.path([(X(0), Y(0)), (X(22.5), Y(0))], color="ink", width=0.7, arrow="->")
    c.path([(X(0), Y(T0) - 0.1), (X(0), Y(T1) + 0.25)], color="ink", width=0.7, arrow="->")
    for k in range(1, 8):
        c.label((X(3 * k), Y(0)), str(3 * k), pos="below", size="scriptsize", gap=2)
    for t in range(T0 + 1, T1 + 1, 2):
        c.label((X(0), Y(t)), str(t), pos="left", size="scriptsize", gap=2)
    c.text((X(22.5), Y(0)), "hours", pos="right", size="footnotesize")
    c.text((X(0), Y(T1) + 0.25), "°C", pos="above", size="footnotesize")
    c.path([(X(h), Y(t)) for h, t in DATA], color="accent", width=1.1)
    for h, t in DATA:
        c.point((X(h), Y(t)), color="accent", r=2.4, hollow=t < 0)
