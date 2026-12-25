"""C6, Chapter 5, fig:ztrf-notch. Two notch filters at 50 Hz for 8000 samples per second.

The zeros are e^(+-i w0) with w0 = 2 pi 50/8000, and the poles are r e^(+-i w0) with r = 0.99 or 0.9. The program
checks the gain 0.6178 at 60 Hz for r = 0.99, the gain 0 at 50 Hz, and that the output for the hum dies out like r^n."""

import cmath
import math

from mhb.figlib import FULL, figure

from _ltis import Ax

RATE = 8000
W0 = 2 * math.pi * 50 / RATE


def gain(hz, r):
    u = cmath.exp(-2j * math.pi * hz / RATE)
    c = math.cos(W0)
    return abs((1 - 2 * c * u + u * u) / (1 - 2 * r * c * u + r * r * u * u))


def run(r, n):
    """The output for the input sin(w0 k), k = 0, 1, ..., from rest."""
    c, y, x = math.cos(W0), [0.0, 0.0], [0.0, 0.0]
    for k in range(n):
        x.append(math.sin(W0 * k))
        y.append(x[-1] - 2 * c * x[-2] + x[-3] + 2 * r * c * y[-1] - r * r * y[-2])
    return y[2:]


assert abs(gain(60, 0.99) - 0.6178) < 5e-5 and gain(50, 0.99) < 1e-12 and gain(50, 0.9) < 1e-12
OUT = {r: run(r, 480) for r in (0.99, 0.9)}
for r, y in OUT.items():
    assert all(abs(v) < 1.12 * r**k for k, v in enumerate(y[:150])) and max(map(abs, y[459:])) < 0.01

ALT = ("Left, two gains that both reach 0 at 50 Hz. The solid one rises steeply on both sides and is near 1 at 0 and "
       "from 150 Hz on. The dashed one rises slowly. A dot marks 0.6178 at 60 Hz on the solid curve. Right, two "
       "outputs: the solid one swings for about 50 milliseconds with falling size, and the dashed one is a short "
       "pulse near the time 0.")


@figure("c6-ztrf-notch", size=(FULL, 1.95), panels=2, aspect="equal", alt=ALT)
def notch(cs):
    a, b = cs
    for k in cs:
        k.view(-0.2, 2.4, -0.18, 1.6)
    ax = Ax(a, (0, 200), (0, 1.1), 2.1, 1.35, xticks=[(50, "50"), (100, "100"), (150, "150")],
            yticks=[(0.5, "0.5"), (1, "1")], xlabel=r"\mathrm{Hz}", over=0.06)
    hz = sorted(set([k / 2 for k in range(0, 401)]))
    ax.curve([(f, gain(f, 0.9)) for f in hz[::4]], color="ink", width=1.0, dash="dashed")
    for part in ([f for f in hz if f <= 50], [f for f in hz if f >= 50]):  # two curves, so that the zero has no miter
        ax.curve([(f, gain(f, 0.99)) for f in part], color="accent", width=1.2)
    a.point(ax(60, gain(60, 0.99)), color="accent", r=2.2)
    a.label(ax(60, gain(60, 0.99)), "0.6178", pos="right", size="scriptsize", gap=4)
    a.caption = "the gain"
    bx = Ax(b, (0, 60), (-0.6, 0.8), 2.1, 1.35, xticks=[(30, "30"), (60, "60")], yticks=[(0.5, "0.5"), (-0.5, "-0.5")],
            xlabel=r"\mathrm{ms}", over=0.06)
    bx.curve([(1000 * k / RATE, v) for k, v in enumerate(OUT[0.99])][::2], color="accent", width=1.2)
    bx.curve([(1000 * k / RATE, v) for k, v in enumerate(OUT[0.9][:160])], color="ink", width=1.0, dash="dashed")
    b.caption = "the output for the hum"
