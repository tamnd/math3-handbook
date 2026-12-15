"""S8, Chapter 9, fig:wgr-opening, fig:wgr-pie, fig:wgr-draw, fig:wgr-two-pies and fig:wgr-day.

fig:wgr-opening: how 24 children come to school (walk 12, bus 6, car 4, bike 2): (a) a bar graph, (b) a pie chart.
fig:wgr-pie: the pie chart of the same data, with the fraction of each slice inside it and the count outside.
fig:wgr-draw: three steps to draw it: (a) a circle and a line from the centre to the top; (b) the first slice of
180 degrees, measured clockwise; (c) all four slices, 180, 90, 60 and 30 degrees.
fig:wgr-two-pies: football in Kim's class (15 of 30, half) and in the whole school (100 of 400, a quarter).
fig:wgr-day: Kim's day of 24 hours: sleep 9, school 6, play 3, meals 2, other 4.

Method: every angle comes from angles() (exact fractions of 360), and check() tests the counts and the angles.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_wgr import SLICE, angles, bars, check, pie

WAYS = ["walk", "bus", "car", "bike"]
COUNTS = [12, 6, 4, 2]


@figure("s8-wgr-opening", size=(FULL, 2.4), panels=2, ratios=(1.3, 1))
def opening(a, b):
    check("children", sum(COUNTS), 24)
    kid(a, "normalsize")
    bars(a, COUNTS, WAYS, w=0.7, gap=0.45, step=2, top=12, uy=0.17, fills=SLICE, size="footnotesize")
    a.text((-0.6, 12 * 0.17 + 0.35), "children", pos="above", size="footnotesize")
    a.caption = "a bar graph"
    kid(b, "normalsize")
    pie(b, COUNTS, labels=WAYS[:3] + [""], outside=["", "", "", "bike"], r=1.35, size="footnotesize", inner=0.6)
    b.caption = "a pie chart"


@figure("s8-wgr-pie", size=(3.4, 2.5))
def reading(c):
    kid(c, "normalsize")
    fr = [Fraction(k, sum(COUNTS)) for k in COUNTS]
    check("fractions", fr, [Fraction(1, 2), Fraction(1, 4), Fraction(1, 6), Fraction(1, 12)])
    check("whole", sum(fr), 1)
    labels = [r"$\frac{1}{2}$", r"$\frac{1}{4}$", r"$\frac{1}{6}$", r"$\frac{1}{12}$"]
    outside = [f"{w}: {k}" for w, k in zip(WAYS, COUNTS, strict=True)]
    pie(c, COUNTS, labels=labels, outside=outside, r=1.15, size="normalsize", inner=0.62)


@figure("s8-wgr-draw", size=(FULL, 2.0), panels=3)
def drawing(a, b, cc):
    ang = angles(COUNTS)
    check("angles", ang, [180, 90, 60, 30])
    check("full turn", sum(ang), 360)
    r = 1.0
    for cv in (a, b, cc):
        kid(cv, "normalsize")
    a.circle((0, 0), r, color="ink", width=0.5)
    a.point((0, 0), r=1.6)
    a.path([(0, 0), (0, r)], color="series1", width=1.1)
    a.caption = "draw a circle and a line"
    pie(b, [12, 12], fills=[SLICE[0], "white"], r=r, edge="ink")
    b.angle((0, 0), (0, -1), (0, 1), label=r"180^\circ", r=14, color="series1")
    b.caption = r"walk: $12 \times 15^\circ = 180^\circ$"
    pie(cc, COUNTS, labels=[r"$180^\circ$", r"$90^\circ$", r"$60^\circ$", r"$30^\circ$"], r=r, size="footnotesize",
        inner=0.58)
    cc.caption = "all four slices"


@figure("s8-wgr-two-pies", size=(FULL, 1.9), panels=2)
def two(a, b):
    for cv, part, total, cap in ((a, 15, 30, "Kim's class: 30 children"),
                                 (b, 100, 400, "the school: 400 children")):
        kid(cv, "normalsize")
        pie(cv, [part, total - part], labels=["football", "other"], r=1.0, size="footnotesize")
        cv.caption = cap
    check("class", Fraction(15, 30), Fraction(1, 2))
    check("school", Fraction(100, 400), Fraction(1, 4))


@figure("s8-wgr-day", size=(3.4, 2.3))
def day(c):
    kid(c, "normalsize")
    hours = [9, 6, 3, 2, 4]
    names = ["sleep", "school", "play", "meals", "other"]
    check("day", sum(hours), 24)
    ang = angles(hours)
    check("angles", ang, [135, 90, 45, 30, 60])
    pie(c, hours, labels=[f"{h} h" for h in hours], outside=names, r=1.2, size="footnotesize", inner=0.64)
