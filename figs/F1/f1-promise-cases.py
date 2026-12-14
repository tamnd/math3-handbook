"""F1, Chapter 1, fig:stmt-promise-cases. The four cases of the promise "if it rains, I take my umbrella".

Each panel is one row of the truth table of p => q, with p "it rains" and q "I take my umbrella": a cloud with rain
or a sun, and an umbrella or none. Only the row p true, q false breaks the promise; its panel has a frame in the accent.
The program takes the rows in the order of the book and computes the value of the implication for each.
"""

import math

from mhb.figlib import FULL, figure, tint

ROWS = [(True, True), (True, False), (False, True), (False, False)]
KEPT = [(not p) or q for p, q in ROWS]
assert KEPT == [True, False, True, True]

ALT = ("Four small scenes. (a) A rain cloud and an open umbrella. (b) A rain cloud and no umbrella; this scene has a "
       "coloured frame. (c) A sun and an umbrella. (d) A sun and no umbrella.")


def cloud(c, x, y):
    for dx, dy, r in ((-0.28, 0, 0.22), (0, 0.12, 0.3), (0.3, 0, 0.22)):
        c.circle((x + dx, y + dy), r, color="muted", width=0.6, fill=tint("muted", 0.8))
    c.polygon([(x - 0.5, y - 0.2), (x + 0.52, y - 0.2), (x + 0.52, y), (x - 0.5, y)], color=None,
              fill=tint("muted", 0.8))
    for k in range(5):
        x0 = x - 0.4 + 0.2 * k
        c.segment((x0, y - 0.32), (x0 - 0.08, y - 0.55), color="muted", width=0.6)


def sun(c, x, y):
    c.circle((x, y), 0.2, color="ink", width=0.6, fill=tint("muted", 0.9))
    for k in range(8):
        t = math.radians(45 * k)
        c.segment((x + 0.27 * math.cos(t), y + 0.27 * math.sin(t)), (x + 0.4 * math.cos(t), y + 0.4 * math.sin(t)),
                  color="ink", width=0.6)


def umbrella(c, x, y):
    r = 0.42
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi * k / 40 for k in range(41)]]
    c.polygon(pts, color="ink", width=0.7, fill=tint("ink", 0.85))
    c.segment((x, y), (x, y - 0.55), width=0.8)
    c.arc((x - 0.09, y - 0.55), 0.09, 180, 360, color="ink", width=0.8)


@figure("f1-promise-cases", size=(FULL, 1.3), panels=4, alt=ALT)
def promise(*panels):
    words = ["rain, umbrella", "rain, no umbrella", "dry, umbrella", "dry, no umbrella"]
    for c, (rain, take), kept, w in zip(panels, ROWS, KEPT, words):
        c.rounded_rect(0, 0, 2, 1.8, 0.12, color="ink" if kept else "accent", width=0.6 if kept else 1.4)
        (cloud if rain else sun)(c, 0.6, 1.3)
        if take:
            umbrella(c, 1.35, 0.75)
        c.caption = w
