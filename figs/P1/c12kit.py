"""Shared drawing for the figures of P1, Chapter 12 (no figure here): a finite Markov chain as discs joined by arrows,
one arrow for each positive entry of the transition matrix, and a loop for each positive diagonal entry.

The matrices are rows: the entry P[i][j] is the probability of a step from state i to state j, so the labels on the
arrows that leave a state add up to 1. `chain` checks this before it draws.
"""

import math

import numpy as np

from mhb.figlib import style


def bend(p, q, rp: float, rq: float, k: float = 0.0, n: int = 24):
    """Samples of the arc from the disc (p, rp) to the disc (q, rq): a quadratic curve whose middle is pushed to the
    left of p -> q by k times the distance, cut at the two circles. Returns the samples and a point for the label."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + k * np.array([-d[1], d[0]])
    ts = np.linspace(0, 1, 400)
    pts = [(1 - t) ** 2 * p + 2 * (1 - t) * t * m + t * t * q for t in ts]
    keep = [x for x in pts if np.linalg.norm(x - p) >= rp and np.linalg.norm(x - q) >= rq]
    step = max(1, len(keep) // n)
    out = keep[::step]
    if not np.allclose(out[-1], keep[-1]):
        out.append(keep[-1])
    return [tuple(x) for x in out], tuple(m * 0.5 + ((p + q) / 2) * 0.5)


def chain(c, P, pos, names, loops, rad: float = 0.36, fmt=lambda x: f"{x:g}", k: float = 0.2, colors=None,
          fills=None, size: str = "footnotesize", lab: bool = True):
    """Draw the chain with the row-stochastic matrix P: state i is a disc of radius rad at pos[i] named names[i].
    loops[i] is the direction in degrees of the loop at i (used only if P[i][i] > 0). An arrow bends to the left
    when the opposite arrow exists too, so the two do not cover each other."""
    P = np.asarray(P, float)
    assert np.allclose(P.sum(axis=1), 1) and (P >= 0).all()
    pos = [np.asarray(p, float) for p in pos]
    n = len(P)
    for i in range(n):
        col = colors[i] if colors else "ink"
        if fills and fills[i]:
            c.region([tuple(pos[i] + rad * np.array([math.cos(t), math.sin(t)]))
                      for t in np.linspace(0, 2 * math.pi, 72, endpoint=False)], color=fills[i], k=0.75)
        c.circle(tuple(pos[i]), rad, color=col, width=style.VECTOR)
        c.text(tuple(pos[i]), names[i], pos="center", size=size)
    for i in range(n):
        for j in range(n):
            if i == j or P[i, j] == 0:
                continue
            kk = k if P[j, i] > 0 else 0.0
            pts, mid = bend(pos[i], pos[j], rad + 0.03, rad + 0.05, k=kk)
            c.path(pts, color="muted", width=style.VECTOR, arrow="->")
            if lab:
                c.label(mid, fmt(P[i, j]), pos="center", size=size, halo=True)
    for i in range(n):
        if P[i, i] == 0:
            continue
        a = loops[i]
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        ctr = pos[i] + (rad + 0.15) * u
        c.arc(tuple(ctr), 0.2, a - 140, a + 140, color="muted", width=style.VECTOR, arrow="->")
        if lab:
            c.label(tuple(pos[i] + (rad + 0.36) * u), fmt(P[i, i]), pos=a, size=size)
