"""N11, Chapter 9, fig:edg-isoperimetric. The sets P, M and Q in a disc and a section of the function."""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

LOW, HIGH = 0.3, 0.8


def left(y):
    return -0.2 + 0.1 * math.sin(3 * y)


def right(y):
    return 0.15 + 0.08 * math.sin(4 * y + 1)


def section(x):
    """The value on the dashed line: LOW at left(0) and HIGH at right(0)."""
    s = (x - left(0)) / (right(0) - left(0))
    return LOW + (HIGH - LOW) * (0.5 + 0.5 * math.tanh(1.6 * (s - 0.5)) / math.tanh(0.8))


assert abs(section(left(0)) - LOW) < 1e-12 and abs(section(right(0)) - HIGH) < 1e-12
assert all(left(-1 + i / 50) + 0.1 < right(-1 + i / 50) for i in range(101))


def end(f, s):
    """The height at which the curve x = f(y) meets the circle, above (s = 1) or below (s = -1)."""
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.hypot(f(s * mid), mid) < 1 else (lo, mid)
    return s * lo


def curve(f):
    a, b = end(f, -1), end(f, 1)
    return [(f(a + (b - a) * i / 60), a + (b - a) * i / 60) for i in range(61)]


def arc(p, q):
    a, b = math.atan2(p[1], p[0]), math.atan2(q[1], q[0])
    return [(math.cos(a + (b - a) * i / 12), math.sin(a + (b - a) * i / 12)) for i in range(1, 12)]


ALT = ("(a) A disc with a shaded wavy strip M from the lower side to the upper side. P is the part on the left and Q "
       "the part on the right. A dashed horizontal diameter. (b) The graph along the diameter: low on the left, a "
       "climb from k to l over the shaded strip M, high on the right.")


@figure("n11-edg-isoperimetric", size=(FULL * 0.9, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def draw(one, two):
    one.view(-1.05, 1.05, -1.05, 1.05)
    a, b = curve(left), curve(right)
    one.polygon(a + arc(a[-1], b[-1]) + b[::-1] + arc(b[0], a[0]), fill=tint("ink", 0.8), color=None, layer=0)
    one.path(a, color="ink", width=0.8)
    one.path(b, color="ink", width=0.8)
    one.polygon([(math.cos(math.pi * i / 90), math.sin(math.pi * i / 90)) for i in range(180)], color="ink", width=1)
    one.segment((-1, 0), (1, 0), color="muted", width=0.8, dash="dashed")
    one.label((-0.6, 0.35), "P", pos="center")
    one.label((0.02, 0.35), "M", pos="center")
    one.label((0.6, 0.35), "Q", pos="center")
    two.view(-1.15, 1.2, -0.32, 1.78)
    x0, x1 = left(0), right(0)
    two.polygon([(x0, 0), (x1, 0), (x1, 1.3), (x0, 1.3)], fill=tint("ink", 0.8), color=None, layer=0)
    two.segment((-1.05, 0), (1.05, 0), color="ink", width=0.8)
    for v, name in ((LOW, "k"), (HIGH, "l")):
        two.segment((-1.05, 1.4 * v), (1.05, 1.4 * v), color="muted", width=0.7, dash="dashed")
        two.label((-1.05, 1.4 * v), name, pos="left", size="footnotesize")
    two.path([(-1 + i / 60, 1.4 * section(-1 + i / 60)) for i in range(121)], color="accent", width=1.4)
    two.label((1, 1.4 * section(1)), "u", pos="above")
    for x, name in ((-0.62, "P"), ((x0 + x1) / 2, "M"), (0.62, "Q")):
        two.label((x, 0), name, pos="below")
