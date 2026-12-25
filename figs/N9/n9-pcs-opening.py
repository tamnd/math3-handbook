"""N9, Chapter 10, fig:pcs-opening. Paths of cars at a traffic light, in the model u_t + (u(1 - u))_x = 0.

The cars arrive with the density 1/4. The light at x = 0 is red for 0 < t < 3. The end of the queue is x = -t/4 up to
the time 4, and then x = s/2 - (3/2) sqrt(s) with s = t - 3. The program asserts that this curve has the speed
1 - 1/4 - u with the density u = (1 - x/s)/2 of the fan, that it starts at (-1, 4), and that the paths of the cars are
continuous and have the speed 1 - u.
"""

from math import sqrt

from mhb.figlib import FULL, figure

END = 7.5


def end_of_queue(t):
    s = t - 3
    return -t / 4 if t <= 4 else s / 2 - 1.5 * sqrt(s)


assert end_of_queue(4) == -1 and abs(end_of_queue(4 + 1e-12) + 1) < 1e-9
for t in (4.5, 6, 7.5, 10):
    speed = (end_of_queue(t + 1e-5) - end_of_queue(t - 1e-5)) / 2e-5
    assert abs(speed - (1 - 0.25 - (1 - end_of_queue(t) / (t - 3)) / 2)) < 1e-8


def car(a):
    """The path of the car that is at x = a at the time 0, as points (x, t)."""
    if a > 0:
        return [(a, 0), (a + 0.75 * END, END)]
    if a >= -4:
        t1, d = -a, -a / 4                      # the car stops at x = -d and starts at the time 3 + d
        pts, s1, c = [(a, 0), (-d, t1), (-d, 3 + d)], d, d
        assert abs(-d - end_of_queue(t1)) < 1e-12
    else:
        r = -3 + sqrt(-4 * a)                   # sqrt(s) at the end of the queue
        s1 = r * r
        x1 = a + 0.75 * (3 + s1)
        assert abs(x1 - end_of_queue(3 + s1)) < 1e-9
        pts, c = [(a, 0), (x1, 3 + s1)], (s1 - x1) ** 2 / (4 * s1)
    if 3 + s1 > END:
        return [(a, 0), (a + 0.75 * END, END)]
    for k in range(1, 81):
        s = s1 + (END - 3 - s1) * k / 80
        pts.append((s - 2 * sqrt(c * s), 3 + s))
    x, y = pts[-2], pts[-1]                     # the speed is 1 - u with u = (1 - x/s)/2
    mid = (x[0] + y[0]) / 2 / ((x[1] + y[1]) / 2 - 3)
    assert abs((y[0] - x[0]) / (y[1] - x[1]) - (1 + mid) / 2) < 1e-3
    return pts


LO, HI = -3.0, 2.6


def clip(pts):
    out = []
    for p, q in zip(pts, pts[1:]):
        a, b = 0.0, 1.0
        if q[0] != p[0]:
            u, v = sorted(((LO - p[0]) / (q[0] - p[0]), (HI - p[0]) / (q[0] - p[0])))
            a, b = max(a, u), min(b, v)
        if a < b:
            for s in (a, b):
                r = (p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1]))
                if not out or abs(out[-1][0] - r[0]) + abs(out[-1][1] - r[1]) > 1e-9:
                    out.append(r)
    return out


ALT = ("The plane with the place x across and the time t upward. Thin lines are the paths of cars. They come from "
       "the left with the same slope, become vertical at a thick line that goes from the light to the left, and stay "
       "vertical for some time. Above t = 4 the thick line curves, and from about t = 5 on it goes back to the "
       "right. A thick vertical segment at x = 0 from t = 0 to t = 3 is the red light. After t = 3 the paths bend to "
       "the right, the first one with the largest speed. The cars that passed before t = 0 move on at the right side.")


@figure("n9-pcs-opening", size=(FULL * 0.85, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(LO, HI, 0, END, xlabel="x", ylabel="t", xticks=[-2, -1, 1, 2], yticks=[3, 4], over=0.15, halo=("y3", "y4"))
    for k in range(-17, 5):
        pts = clip(car(0.5 * k))
        if len(pts) > 1:
            c.path(pts, color="muted", width=0.5)
    ts = [END * k / 200 for k in range(201)]
    c.path([(end_of_queue(t), t) for t in ts], color="series1", width=1.6)
    c.segment((0, 0), (0, 3), color="series2", width=2.6)
