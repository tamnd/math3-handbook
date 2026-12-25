"""C1, Chapter 10, fig:osm-implicit. The equation y' = -50 (y - cos t), y(0) = 0, on 0 <= t <= 1.5. Its solutions are
drawn to cos t within a time of about 1/50. (a) Euler's method with h = 0.03 (50h = 1.5) and h = 0.042 (50h = 2.1).
(b) The implicit Euler method with h = 0.1 and h = 0.3. The program checks that explicit Euler with h = 0.042 grows past
10 by t = 1.47, that with h = 0.03 it ends within 0.03 of cos 1.5, and that both implicit runs end within 0.025 of
cos 1.5."""

import math

import numpy as np

from _osm import euler, implicit_euler, solve
from mhb.figlib import WIDE, figure

f = lambda t, y: -50 * (y - math.cos(t))
jac = lambda t, y: np.array([[-50.0]])
RUNS = {}
for name, step, h in (("e1", euler, 0.03), ("e2", euler, 0.042), ("i1", implicit_euler(jac), 0.1),
                      ("i2", implicit_euler(jac), 0.3)):
    n = int(round(1.5 / h)) if name != "e2" else 35
    RUNS[name] = (h, solve(step, f, 0, [0.0], h, n)[:, 0])
assert abs(RUNS["e2"][1][-1]) > 10 and abs(RUNS["e1"][1][-1] - math.cos(1.5)) < 0.03
assert all(abs(RUNS[k][1][-1] - math.cos(1.5)) < 0.025 for k in ("i1", "i2")), [RUNS[k][1][-1] for k in RUNS]
TOP, BOT = 3.3, -2.5

ALT = ("Two panels side by side, t from 0 to 1.5 and y from -2.5 to 3.3, each with the grey curve cos t. Panel (a), "
       "Euler's method: with h = 0.03 the values jump above and below the curve for the first few steps and then "
       "follow it; with h = 0.042 the values swing between about 2 and 0 and then ever wider, and leave the panel "
       "near t = 0.4. Panel (b), the implicit Euler method: the values rise close to the curve, with h = 0.3 in one "
       "step and with h = 0.1 in two steps, and then follow it closely, with no swings.")


def clip(h, ys):
    pts = []
    for k, y in enumerate(ys):
        pts.append((k * h, y))
        if not BOT <= y <= TOP:
            break
    return pts


@figure("c1-osm-implicit", size=(WIDE, 2.2), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, keys, title in ((a, ("e1", "e2"), "explicit Euler"), (b, ("i1", "i2"), "implicit Euler")):
        c.axes(0, 1.5, BOT, TOP, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-2, -1, 1, 2, 3], over=0.08,
               halo=True)
        c.function(math.cos, 0, 1.5, color="muted", width=0.8)
        for i, k in enumerate(keys):
            h, ys = RUNS[k]
            col = f"series{i + 1}"
            pts = clip(h, ys)
            c.polyline([(t, max(BOT, min(TOP, y))) for t, y in pts], color=col, width=0.9,
                       dash="solid" if i == 0 else "dashed")
            for t, y in pts:
                if BOT <= y <= TOP:
                    c.point((t, y), r=1.1, color=col)
            c.label((1.5, -1.3 - 0.5 * i), f"h = {h}", pos="left", size="footnotesize", color=col)
        c.caption = title
