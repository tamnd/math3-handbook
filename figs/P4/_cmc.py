"""P4, Chapter 2: helpers for the figures of the chapter on Markov chains on countable spaces.

The rain record of Los Angeles, read from examples/P4/data/la-rain-djf.csv, and the drawing of a chain as a graph:
round nodes, bent arrows between them and loops.
"""

import csv
import datetime
import math
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "examples", "P4", "data",
                    "la-rain-djf.csv")


def winters():
    """The 30 winters as lists of 0 (dry) and 1 (wet), with the first day of each."""
    out, cur, prev, first = [], [], None, []
    with open(DATA, newline="") as f:
        for row in list(csv.reader(f))[1:]:
            d = datetime.date.fromisoformat(row[0])
            if prev is not None and (d - prev).days != 1:
                out.append(cur)
                cur = []
            if not cur:
                first.append(d)
            cur.append(1 if float(row[1]) > 0 else 0)
            prev = d
    out.append(cur)
    return out, first


def counts(ws):
    """The counts n[i][j] of the pairs of consecutive days in the same winter."""
    n = [[0, 0], [0, 0]]
    for w in ws:
        for s, t in zip(w, w[1:]):
            n[s][t] += 1
    return n


def walk_step(rng, x, p):
    """One step of the reflected walk on N with the probability p of a step up."""
    if rng.random() < p:
        return x + 1
    return max(x - 1, 0)


def reflected(rng, p, n, x0=0):
    """A path X_0, ..., X_n of the reflected walk, drawn with one uniform per step."""
    u = rng.random(n)
    x = np.empty(n + 1, dtype=int)
    x[0] = x0
    for k in range(n):
        x[k + 1] = x[k] + 1 if u[k] < p else max(x[k] - 1, 0)
    return x


def node(c, p, text, r=0.22, color="ink", fill=None, size="footnotesize"):
    """A round node of radius r (in the units of the canvas) with text in its centre."""
    c.circle(p, r, color=color, width=0.6, fill=fill)
    c.label(p, text, pos="center", size=size)


def bend(c, p, q, r=0.22, k=0.25, label=None, side=1, color="ink", size="scriptsize", lgap=0.13):
    """An arrow from the node at p to the node at q, bent to the left by k times the distance. The label sits at the
    middle, lgap units further out on the same side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.hypot(*d))
    nrm = np.array([-d[1], d[0]]) / L
    m = (p + q) / 2 + side * k * L * nrm
    t = np.linspace(0, 1, 40)
    pts = [(1 - s) ** 2 * p + 2 * (1 - s) * s * m + s ** 2 * q for s in t]
    pts = [x for x in pts if np.hypot(*(x - p)) > r + 0.02 and np.hypot(*(x - q)) > r + 0.03]
    c.path([tuple(x) for x in pts], color=color, width=0.6, arrow="->")
    if label:
        mid = 0.25 * p + 0.5 * m + 0.25 * q + side * lgap * nrm
        c.label(tuple(mid), label, pos="center", size=size)


def loop(c, p, ang, r=0.22, label=None, color="ink", size="scriptsize", lr=0.42, s=0.15):
    """A loop at the node at p, pointing in the direction ang (degrees)."""
    p = np.asarray(p, float)
    a = math.radians(ang)
    u = np.array([math.cos(a), math.sin(a)])
    w = np.array([-u[1], u[0]])
    ctr = p + u * (r + s - 0.02)
    pts = [tuple(ctr + s * (math.cos(t) * u + math.sin(t) * w)) for t in np.linspace(-2.2, 2.2, 40)]
    c.path(pts, color=color, width=0.6, arrow="->")
    if label:
        c.label(tuple(p + u * (r + lr)), label, pos="center", size=size)
