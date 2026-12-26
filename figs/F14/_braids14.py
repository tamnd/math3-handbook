"""Helpers for the pictures of braids in F14 Monoidal Categories.

A braid is a list of numbers, i for s_i and -i for its inverse. As in Chapter 5 the last letter is the highest crossing,
and in s_i the strand that comes from place i on the upper left lies in front. `run` follows the strands, `braid` draws
them with a gap in each strand that lies behind, and `artin` gives the action on the free group, which tells two braids
apart. A letter j of a free word is the generator x_j, and -j is its inverse.
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import style

from _strings14 import down, strand


def run(word, n: int):
    """The rows of strands from top to bottom, and for each crossing the pair (strand in front, strand behind)."""
    rows, pairs = [list(range(1, n + 1))], []
    for x in reversed(word):
        row, i = list(rows[-1]), abs(x) - 1
        pairs.append((row[i], row[i + 1]) if x > 0 else (row[i + 1], row[i]))
        row[i], row[i + 1] = row[i + 1], row[i]
        rows.append(row)
    return rows, pairs


def reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def artin(word, n: int):
    """The images of x_1, ..., x_n under the braid, as reduced words."""
    images = [[j] for j in range(1, n + 1)]
    for x in reversed(word):
        i = abs(x)
        put = {i: [i + 1], i + 1: [-(i + 1), i, i + 1]} if x > 0 else {i: [i, i + 1, -i], i + 1: [i]}
        images = [reduce([z for y in w for z in (put.get(abs(y), [abs(y)]) if y > 0 else
                                                 [-u for u in reversed(put.get(abs(y), [abs(y)]))])]) for w in images]
    return images


def behind(c, pts, front, gap: float, **kw):
    """Draw the strand pts with a gap where it is nearer than gap to the strand front."""
    pieces = [[]]
    for p in pts:
        if np.min(np.hypot(*(np.asarray(front, float) - p).T)) < gap:
            if pieces[-1]:
                pieces.append([])
        else:
            pieces[-1].append(p)
    for piece in pieces:
        if piece:
            strand(c, piece, **kw)


def braid(c, word, n: int, x0: float = 0.0, top: float = 0.0, dx: float = 0.8, dy: float = 0.8, tail: float = 0.2,
          gap: float = 0.13, colors=(), widths=(), above=(), below=()):
    """Draw a braid with the first strand at x0 and the upper ends at the height top. colors, widths and the names above
    belong to the strands in their order at the top, and the names below to the places. Returns the lowest height."""
    rows, pairs = run(word, n)
    low = top - 2 * tail - dy * len(word)
    lines = {}                                         # for each strand its curve in each layer
    for s in range(1, n + 1):
        ends = [(x0 + dx * row.index(s), top - tail - dy * k) for k, row in enumerate(rows)]
        lines[s] = [down([p, q], 60) for p, q in zip(ends, ends[1:])]
    for s, parts in lines.items():
        pieces = [[np.array([x0 + dx * (s - 1), top])]]
        for k, (f, b) in enumerate(pairs):
            for p in parts[k]:
                if s == b and np.min(np.hypot(*(np.asarray(lines[f][k]) - p).T)) < gap:
                    if pieces[-1]:
                        pieces.append([])
                else:
                    pieces[-1].append(p)
        pieces[-1].append(np.array([x0 + dx * rows[-1].index(s), low]))
        for piece in pieces:
            strand(c, piece, color=colors[s - 1] if colors else "ink", width=widths[s - 1] if widths else style.CURVE)
    for s, tex in enumerate(above):
        c.label((x0 + dx * s, top + 0.2), tex, pos="center", size="small")
    for s, tex in enumerate(below):
        c.label((x0 + dx * s, low - 0.22), tex, pos="center", size="small")
    return low
