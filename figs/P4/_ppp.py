"""Helpers of the figures of P4, Chapter 5: the data files, step paths, bars and Poisson probabilities."""

import csv
import math
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "examples" / "P4" / "data"


def column(name, col):
    """One column of a data file, as strings."""
    with open(DATA / name, newline="") as f:
        return [row[col] for row in csv.DictReader(f)]


def quakes():
    """The times (decimal years) and the magnitudes of the earthquakes of magnitude 7 or more, 1990 to 2019."""
    out = []
    for s in column("earthquakes-m7.csv", "time"):
        t = datetime.fromisoformat(s.replace("Z", ""))
        y0, y1 = datetime(t.year, 1, 1), datetime(t.year + 1, 1, 1)
        out.append(t.year + (t - y0) / (y1 - y0))
    mags = [float(m) for m in column("earthquakes-m7.csv", "mag")]
    assert len(out) == len(mags) == 457 and out == sorted(out)
    return out, mags


def pois(k, m):
    """The probability of k under the Poisson law of mean m."""
    return math.exp(-m) * m ** k / math.factorial(k)


def steps(times, jumps, end, start=0.0, x0=0.0):
    """The corners of the step path that starts at (x0, start) and jumps by jumps[i] at times[i]."""
    pts, y = [(x0, start)], start
    for t, j in zip(times, jumps):
        pts += [(t, y), (t, y + j)]
        y += j
    return pts + [(end, y)]


def bar(p, x0, x1, h, color, k=0.7, width=0.4):
    """A bar from 0 to h over [x0, x1], in the tint k of the colour (0 is the full colour), with an edge."""
    p.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], color=color, k=k, edge=color, width=width)
