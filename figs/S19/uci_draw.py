"""Helpers for the figures of S19, Chapter 5: the unit circle and the point of an angle."""
import math


def P(deg, r=1.0):
    """The point at the distance r from the origin on the terminal side of the angle deg (in degrees)."""
    t = math.radians(deg)
    return (r * math.cos(t), r * math.sin(t))


def frame(a, lim=1.4, ticks=True):
    """Axes from -lim to lim and the unit circle; the numbers of the axes are on white boxes."""
    t = [-1, 1] if ticks else []
    a.axes(-lim, lim, -lim, lim, xticks=t, yticks=t, zero="", halo=True)   # the circle runs through 1 and -1
    a.circle((0, 0), 1.0, color="muted")


def sweep(a, deg, r=0.28, color="accent"):
    """An arrow along an arc of radius r from the positive x-axis through the angle deg (any sign, any size)."""
    n = max(12, int(abs(deg) / 6))
    pts = []
    for i in range(n + 1):
        t = math.radians(deg * i / n)
        rr = r + 0.06 * abs(deg * i / n) / 360       # a spiral, so that a turn past 360 degrees stays visible
        pts.append((rr * math.cos(t), rr * math.sin(t)))
    a.polyline(pts[:-1], color=color)
    a.arrow(pts[-2], pts[-1], color=color)
    return pts[n // 2]
