"""F1, Chapter 1, fig:stmt-switches. Two switches in series compute "and"; two in parallel compute "or".

(a) Series: switches A and B on one wire, both closed, so the lamp is on. (b) Parallel: A open and B closed, so the
lamp is on. Under each circuit the four states of the switches with the state of the lamp (1 closed or on, 0 open or
off); the drawn state is in the accent. The lamp columns are computed from the circuits: series is min, parallel is max.
"""

import math

from mhb.figlib import FULL, figure, tint

STATES = [(1, 1), (1, 0), (0, 1), (0, 0)]
SERIES = [min(a, b) for a, b in STATES]
PARALLEL = [max(a, b) for a, b in STATES]
assert SERIES == [1, 0, 0, 0] and PARALLEL == [1, 1, 1, 0]

ALT = ("Two circuits with a battery, two switches A and B and a lamp. Left: the switches one after the other, both "
       "closed, the lamp lit. Right: the switches on two parallel branches, A open and B closed, the lamp lit. Under "
       "each circuit a small table of the four states of the switches and the lamp.")


def switch(c, x, y, closed, name):
    """A switch from (x, y) to (x + 0.6, y): two terminals and a lever, flat when closed, raised when open."""
    c.point((x, y), hollow=True, r=1.5)
    c.point((x + 0.6, y), hollow=True, r=1.5)
    a = 0 if closed else math.radians(32)
    c.segment((x, y), (x + 0.62 * math.cos(a), y + 0.62 * math.sin(a)), width=1.1,
              color="accent" if closed else "ink")
    c.label((x + 0.3, y + 0.32) if closed else (x + 0.1, y + 0.34), name, pos="center")


def battery(c, x, y0, y1):
    """A battery on the vertical wire x from y0 to y1."""
    m = (y0 + y1) / 2
    c.segment((x, y0), (x, m - 0.07))
    c.segment((x, m + 0.07), (x, y1))
    c.segment((x - 0.2, m + 0.07), (x + 0.2, m + 0.07), width=1.0)
    c.segment((x - 0.1, m - 0.07), (x + 0.1, m - 0.07), width=2.0)


def lamp(c, x, y, on):
    r = 0.2
    c.circle((x, y), r, color="ink", width=0.8, fill=tint("accent", 0.55) if on else "white")
    d = r / math.sqrt(2)
    c.segment((x - d, y - d), (x + d, y + d), width=0.5)
    c.segment((x - d, y + d), (x + d, y - d), width=0.5)
    if on:
        for k in range(8):
            t = math.radians(22.5 + 45 * k)
            if abs(math.cos(t)) > 0.5:
                c.segment((x + 0.28 * math.cos(t), y + 0.28 * math.sin(t)),
                          (x + 0.4 * math.cos(t), y + 0.4 * math.sin(t)), color="accent", width=0.6)


def table(c, x0, lamp_col, mark):
    """The four states under a circuit; row `mark` is the state that the circuit shows."""
    xs = [x0, x0 + 0.5, x0 + 1.15]
    for x, h in zip(xs, ["A", "B", r"\text{lamp}"]):
        c.label((x, -0.55), h, pos="center")
    c.segment((x0 - 0.3, -0.75), (x0 + 1.5, -0.75), width=0.4)
    for i, ((a, b), l) in enumerate(zip(STATES, lamp_col)):
        y = -0.98 - 0.3 * i
        col = "accent" if i == mark else "ink"
        for x, v in zip(xs, (a, b, l)):
            c.label((x, y), str(v), pos="center", color=col)


@figure("f1-switches", size=(FULL, 2.6), panels=2, alt=ALT)
def switches(a, b):
    # (a) in series, both closed
    battery(a, 0, 0, 1.2)
    a.segment((0, 1.2), (0.5, 1.2))
    switch(a, 0.5, 1.2, True, "A")
    a.segment((1.1, 1.2), (1.6, 1.2))
    switch(a, 1.6, 1.2, True, "B")
    a.polyline([(2.2, 1.2), (2.8, 1.2), (2.8, 0.8)])
    lamp(a, 2.8, 0.6, SERIES[0] == 1)
    a.polyline([(2.8, 0.4), (2.8, 0), (0, 0)])
    table(a, 0.8, SERIES, 0)
    a.caption = r"in series: $p \wedge q$"
    # (b) in parallel, A open and B closed
    battery(b, 0, 0, 1.2)
    b.polyline([(0, 1.2), (0.5, 1.2)])
    b.polyline([(0.5, 1.55), (0.5, 0.85)])
    for y, closed, name in ((1.55, False, "A"), (0.85, True, "B")):
        b.segment((0.5, y), (0.9, y))
        switch(b, 0.9, y, closed, name)
        b.segment((1.5, y), (1.9, y))
    b.polyline([(1.9, 1.55), (1.9, 0.85)])
    b.polyline([(1.9, 1.2), (2.6, 1.2), (2.6, 0.8)])
    lamp(b, 2.6, 0.6, PARALLEL[2] == 1)
    b.polyline([(2.6, 0.4), (2.6, 0), (0, 0)])
    table(b, 0.7, PARALLEL, 2)
    b.caption = r"in parallel: $p \vee q$"
