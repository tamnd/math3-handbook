"""P7, Chapter 5, fig:mzes-criteria. The sum of squares, the sum of absolute values and Huber's loss (cut 1.345 times
4.448) for Newcomb's 66 values. From each its least value is subtracted, and the rest is divided by its value at 34.
"""

from mhb.figlib import WIDE, figure

COUNTS = {-44: 1, -2: 1, 16: 2, 19: 1, 20: 1, 21: 2, 22: 2, 23: 3, 24: 5, 25: 5, 26: 5, 27: 6, 28: 7, 29: 5, 30: 3, 31: 2,
          32: 5, 33: 2, 34: 1, 36: 4, 37: 1, 39: 1, 40: 1}
CUT = 1.345 * 1.4826 * 3


def huber(r):
    r = abs(r)
    return r * r / 2 if r <= CUT else CUT * r - CUT * CUT / 2


LOSSES = {"squares": lambda r: r * r / 2, "absolute": abs, "huber": huber}


def total(loss, t):
    return sum(m * loss(v - t) for v, m in COUNTS.items())


def lowest(loss, lo=20.0, hi=34.0):
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if total(loss, a) <= total(loss, b) else (a, hi)
    return (lo + hi) / 2


LOW = {k: lowest(f) for k, f in LOSSES.items()}
assert abs(LOW["squares"] - 26.21) < 5e-3 and abs(LOW["absolute"] - 27) < 1e-6 and abs(LOW["huber"] - 27.38) < 5e-3


def scaled(name, t):
    f = LOSSES[name]
    low = total(f, LOW[name])
    return (total(f, t) - low) / (total(f, 34) - low)


GRID = [20 + 0.1 * i for i in range(141)]
ALT = ("Three curves over the centers from 20 to 34, all 0 at their lowest points 26.21, 27 and 27.38 and all 1 at 34. The "
       "solid curve is a parabola. The dashed curve consists of short straight pieces. The dotted curve is close to it.")


@figure("p7-mzes-criteria", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def criteria(c):
    c.axes(20, 34.3, 0, 1.22, xlabel="\\theta", ylabel="", xticks=[20, 22, 24, 26, 28, 30, 32, 34], yticks=[0.5, 1], over=0.05,
           zero="", origin=(20, 0))
    c.curve([(t, scaled("squares", t)) for t in GRID])
    c.curve([(t, scaled("absolute", t)) for t in GRID], color="ink", dash="dashed", width=0.9)
    c.curve([(t, scaled("huber", t)) for t in GRID], color="ink", dash="dotted", width=1.3)
    for x in LOW.values():
        c.point((x, 0), r=1.4)
