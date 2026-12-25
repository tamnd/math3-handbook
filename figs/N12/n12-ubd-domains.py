"""N12, Chapter 1, fig:ubd-domains. The four domains of the derivative in L^2(0, 1): H^1(0, 1), the subspaces
u(0) = 0 and u(0) = u(1), and C_c^infty(0, 1) inside both.

Each region holds a small graph of a typical function of that domain and of no smaller one. The program checks the
boundary values of the four functions: 0.4 + 0.6 x + 0.25 sin(2 pi x) has u(0) = 0.4 and u(1) = 1; x + 0.3 sin(2 pi x)
has u(0) = 0 and u(1) = 1; 0.6 + 0.4 sin(2 pi x) has u(0) = u(1) = 0.6; and the bump vanishes outside [0.2, 0.8]. It
also checks that each graph lies in its region and in no other.
"""

import math

from mhb.figlib import FULL, figure, tint


def bump(x):
    t = (x - 0.5) / 0.3
    return math.exp(1 - 1 / (1 - t * t)) if abs(t) < 1 else 0.0


FUNS = {
    "h1": lambda x: 0.4 + 0.6 * x + 0.25 * math.sin(2 * math.pi * x),
    "zero": lambda x: x + 0.3 * math.sin(2 * math.pi * x),
    "per": lambda x: 0.6 + 0.4 * math.sin(2 * math.pi * x),
    "cc": lambda x: 0.95 * bump(x),
}
u = FUNS
assert abs(u["h1"](0) - 0.4) < 1e-12 and abs(u["h1"](1) - 1.0) < 1e-12
assert u["zero"](0) == 0 and abs(u["zero"](1) - 1) < 1e-12
assert abs(u["per"](0) - u["per"](1)) < 1e-12 and u["per"](0) != 0
assert all(u["cc"](x) == 0 for x in (0, 0.1, 0.2, 0.8, 0.9, 1)) and u["cc"](0.5) > 0.9

# The regions, as (x0, y0, x1, y1) in the units of the canvas.
H1 = (0.0, 0.0, 12.0, 6.4)
ZERO = (0.4, 0.4, 7.6, 4.4)
PER = (4.4, 0.4, 11.6, 4.4)
CC = (4.8, 0.8, 7.2, 3.0)
# The small graphs, as (x0, y0, width, height); the values -0.1 to 1.3 fill the height.
PLOT = {"h1": (8.6, 4.75, 2.6, 1.3), "zero": (1.0, 1.0, 2.6, 1.6), "per": (8.4, 1.0, 2.6, 1.6),
        "cc": (5.0, 1.0, 2.0, 1.2)}


def inside(box, r):
    x, y, w, h = box
    return r[0] < x and x + w < r[2] and r[1] < y and y + h < r[3]


REGIONS = {"h1": H1, "zero": ZERO, "per": PER, "cc": CC}
OWN = {"h1": {"h1"}, "zero": {"h1", "zero"}, "per": {"h1", "per"}, "cc": {"h1", "zero", "per", "cc"}}
for k, box in PLOT.items():
    assert {r for r, rect in REGIONS.items() if inside(box, rect)} == OWN[k], k
    x, y, w, h = box
    corners = [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]
    for r, rect in REGIONS.items():   # a graph does not cross the edge of any region
        n_in = sum(rect[0] < a < rect[2] and rect[1] < b < rect[3] for a, b in corners)
        assert n_in in (0, 4), (k, r)

ALT = ("A large rounded box labeled H^1(0, 1). Inside it, two overlapping boxes, labeled u(0) = 0 on the left and "
       "u(0) = u(1) on the right. In their overlap a small shaded box labeled C_c^infty(0, 1). Each region holds a "
       "small graph on [0, 1] with its baseline: in H^1 alone a curve from 0.4 to 1; in u(0) = 0 alone a curve from "
       "0 to 1; in u(0) = u(1) alone a wave that starts and ends at 0.6; in C_c^infty a bump that is zero near both "
       "ends.")


def mini(c, key):
    x, y, w, h = PLOT[key]
    lo, hi = -0.1, 1.3
    yy = lambda v: y + (v - lo) / (hi - lo) * h
    c.segment((x, yy(0)), (x + w, yy(0)), color="muted", width=0.4)
    for t in (0, 1):
        c.segment((x + t * w, yy(0) - 0.08), (x + t * w, yy(0) + 0.08), color="muted", width=0.4)
    f = FUNS[key]
    pts = [(x + w * i / 200, yy(f(i / 200))) for i in range(201)]
    c.curve(pts, color="accent", width=0.9)


@figure("n12-ubd-domains", size=(FULL * 0.85, 2.4), alt=ALT)
def domains(c):
    c.rounded_rect(*H1, 0.3, color="ink", width=0.6, fill="white")
    c.rounded_rect(*ZERO, 0.25, color="ink", width=0.6)
    c.rounded_rect(*PER, 0.25, color="ink", width=0.6)
    c.rounded_rect(*CC, 0.2, color="accent", width=0.6, fill=tint("accent", 0.85))
    c.label((0.3, 6.0), r"H^1(0, 1)", pos="right")
    c.label((0.7, 4.0), r"u(0) = 0", pos="right", size="small")
    c.label((11.3, 4.0), r"u(0) = u(1)", pos="left", size="small")
    c.label((6.0, 2.65), r"C_c^\infty(0, 1)", pos="center", size="small")
    for k in PLOT:
        mini(c, k)
