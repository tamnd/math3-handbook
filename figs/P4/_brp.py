"""Helpers of the figures of P4, Chapter 8: Lotka's law, its generating function, and simulated branching processes."""

import csv
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "examples" / "P4" / "data" / "lotka1920.csv"


def lotka():
    """The law of the number of sons: Lotka's table of 1931 divided by its sum."""
    with open(DATA, newline="") as h:
        rows = [r for r in csv.reader(x for x in h if not x.startswith("#"))][1:]
    c = np.array([float(r[1]) for r in rows])
    assert [int(r[0]) for r in rows] == list(range(11)) and c.sum() == 9999
    return c / c.sum()


def gf(p, s):
    """f(s), the sum of p_k s^k."""
    return float(np.polyval(p[::-1], s))


def extinction(f, tol=1e-13):
    """The limit of the iterates of f from 0."""
    s = 0.0
    while f(s) - s >= tol:
        s = f(s)
    return s


def sizes(rng, p, n):
    """Z_0, ..., Z_n of one line with the offspring law p, by the counts of the individuals with k children."""
    z, k = [1], np.arange(len(p))
    for _ in range(n):
        z.append(int(rng.multinomial(z[-1], p) @ k) if z[-1] else 0)
    return z


def layout(children):
    """The places of a plane tree. children[v] lists the children of v, and 0 is the founder. A leaf takes the next
    free column, and a parent stands over the middle of its first and last child. Returns x and the generation."""
    x, gen, free = {}, {0: 0}, [0]

    def place(v):
        for w in children[v]:
            gen[w] = gen[v] + 1
            place(w)
        if children[v]:
            x[v] = (x[children[v][0]] + x[children[v][-1]]) / 2
        else:
            x[v] = free[0]
            free[0] += 1

    place(0)
    return x, gen


def bar(p, x0, x1, h, color, k=0.7, width=0.4):
    """A bar from 0 to h over [x0, x1], in the tint k of the colour (0 is the full colour), with an edge."""
    p.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], color=color, k=k, edge=color, width=width)
