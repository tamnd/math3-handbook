"""Helpers for the figures of S9, Chapter 4 (speed): the frame of a distance-time graph and a journey drawn on it
from its legs, and a track of positions at equal times.

This module is imported only by the programs s9-spd-*.py, so a change here draws only those figures again."""

from __future__ import annotations

from fractions import Fraction

from _s9 import nf


def frame(c, xmax, ymax, xstep, ystep, sx: float = 1.0, sy: float = 1.0, xname: str = "", yname: str = "",
          xlabels=None, ylabels=None):
    """The grid and the axes of a graph from 0 to xmax and 0 to ymax, ticks every xstep and ystep; sx and sy are the
    canvas lengths of one unit. Gives back the map P(x, y) from graph values to canvas points."""
    P = lambda x, y: (float(x) * sx, float(y) * sy)  # noqa: E731
    nx, ny = round(Fraction(xmax) / Fraction(xstep)), round(Fraction(ymax) / Fraction(ystep))
    for i in range(nx + 1):
        c.path([P(i * xstep, 0), P(i * xstep, ymax)], color="light", width=0.4, layer=0)
    for j in range(ny + 1):
        c.path([P(0, j * ystep), P(xmax, j * ystep)], color="light", width=0.4, layer=0)
    c.path([P(0, 0), (float(xmax) * sx + 0.4, 0)], color="ink", width=0.5, arrow="->")
    c.path([P(0, 0), (0, float(ymax) * sy + 0.4)], color="ink", width=0.5, arrow="->")
    for i in range(1, nx + 1):
        lab = xlabels[i] if xlabels else nf(Fraction(i) * Fraction(xstep))
        if lab:
            c.label(P(i * xstep, 0), lab, pos="below", size="footnotesize", gap=2.5)
    for j in range(1, ny + 1):
        lab = ylabels[j] if ylabels else nf(Fraction(j) * Fraction(ystep))
        if lab:
            c.label(P(0, j * ystep), lab, pos="left", size="footnotesize", gap=2.5)
    c.label(P(0, 0), "0", pos="below left", size="footnotesize", gap=2.5)
    if xname:
        c.text((float(xmax) * sx / 2, -0.7), xname, pos="center", size="small")
    if yname:
        c.text((0, float(ymax) * sy + 0.65), yname, pos="right", size="small")
    return P


def journey(c, P, legs, start=(0, 0), color: str = "accent", dots: bool = True, dash: str = "solid"):
    """A journey on a distance-time graph: from `start`, each leg (time, change of distance) is a straight piece.
    A leg with a change of 0 is a stop (a flat piece). Gives back the corners (time, distance) as Fractions."""
    t, d = Fraction(start[0]), Fraction(start[1])
    pts = [(t, d)]
    for dt, dd in legs:
        assert dt > 0, "each leg takes some time"
        t, d = t + Fraction(dt), d + Fraction(dd)
        pts.append((t, d))
    c.curve([P(x, y) for x, y in pts], color=color, dash=dash)
    if dots:
        for x, y in pts:
            c.point(P(x, y), color=color, r=1.8)
    return pts


def track(c, positions, y: float = 0.0, scale: float = 1.0, color: str = "accent", label=None, r: float = 2.2,
          marks=None, end=None):
    """A straight track with a dot at the position of a mover after each equal step of time (positions in the units
    of the story, scale = canvas length of one unit). Under each dot goes marks[k] (the time), by default k. end:
    the length of the track, by default the last position."""
    end = float(end if end is not None else max(positions)) * scale
    c.path([(0, y), (end + 0.3, y)], color="muted", width=0.6)
    for k, p in enumerate(positions):
        c.point((float(p) * scale, y), color=color, r=r)
        c.label((float(p) * scale, y), marks[k] if marks else str(k), pos="below", size="footnotesize", gap=3)
    if label:
        c.text((-0.25, y), label, pos="left", size="small")
