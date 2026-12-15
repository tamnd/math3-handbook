"""Helpers for the figures of S4, Chapter 4 (Multiplying by 10, 100 and 1000). It has no @figure, so it draws
nothing by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    chart          a place value chart with a row of digits for each number, which gives back the middle of each cell
    shift          curved arrows that carry each digit of one row to its new place in the next row
    blocks, tex    base ten blocks in a row, and a whole number in TeX (from s4kit_mil)
    child          Lan, Ben and Kim, as in S2 and S3 (from s4kit_mil)
    pack           a pack of 100 pencils seen from the front

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. A digit that a 0 fills after
a shift is drawn in the accent.
"""

from __future__ import annotations

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import blocks, child, tex  # noqa: E402,F401
from s4kit_front import FILL, LIGHT, LINE, THIN  # noqa: E402,F401

from mhb.figlib import tint  # noqa: E402

PLACES = ["millions", "hundred thousands", "ten thousands", "thousands", "hundreds", "tens", "ones"]
SHORT = {"hundred thousands": "hundred\nthousands", "ten thousands": "ten\nthousands"}


def digits_in(n: int, k: int) -> list[str]:
    """The digits of n right aligned in k places, with ' ' for an empty place on the left."""
    s = str(n)
    assert len(s) <= k, "the chart is too small for the number"
    return list(s.rjust(k))


def chart(c, rows, k=5, at=(0.0, 0.0), cw=0.9, ch=0.55, hh=0.6, size="large", head="footnotesize", new=None,
          names=None):
    """A place value chart with the k places on the right of PLACES (or `names`) as headings, and under them one row
    for each number of `rows`, top to bottom. new[i] is how many ones-end digits of row i to draw in the accent (the
    zeros that a shift brings in). Gives back cell(i, j): the middle of the cell of row i and place j (j = 0 is the
    leftmost place)."""
    names = names or PLACES[-k:]
    x0, y0 = at
    top = y0 + len(rows) * ch
    for j, name in enumerate(names):
        x = x0 + j * cw
        c.polygon([(x, top), (x + cw, top), (x + cw, top + hh), (x, top + hh)], color="ink", width=THIN, fill=LIGHT)
        lines = SHORT.get(name, name).split("\n")
        for m, part in enumerate(lines):
            dy = (len(lines) - 1) * 0.06 - m * 0.12
            c.text((x + cw / 2, top + hh / 2 + dy), part, pos="center", size=head)

    def cell(i, j):
        return (x0 + (j + 0.5) * cw, top - (i + 0.5) * ch)

    for i, n in enumerate(rows):
        ds = digits_in(n, k) if isinstance(n, int) else list(str(n).rjust(k))
        nn = (new or [0] * len(rows))[i]
        for j, d in enumerate(ds):
            x, y = x0 + j * cw, top - (i + 1) * ch
            c.polygon([(x, y), (x + cw, y), (x + cw, y + ch), (x, y + ch)], color="ink", width=THIN, fill="white")
            if d != " ":
                c.label(cell(i, j), d, pos="center", size=size, color="accent" if j >= k - nn else "ink")
    c.polygon([(x0, y0), (x0 + k * cw, y0), (x0 + k * cw, top + hh), (x0, top + hh)], color="ink", width=LINE)
    return cell


def shift(c, cell, i, js, by, side="right", color="accent", bend=0.35):
    """For each place j in js, a curved arrow from the digit in row i, place j, to row i + 1, place j - by (by > 0
    moves to the left, a bigger place; by < 0 moves to the right). The arrows bow out to `side` of the digit."""
    for j in js:
        (xa, ya), (xb, yb) = cell(i, j), cell(i + 1, j - by)
        xa += 0.12 if xb > xa else -0.12
        ya -= 0.13
        xb += -0.1 if xb > xa else 0.1
        yb += 0.15
        t = np.linspace(0, 1, 31)
        mx = (xa + xb) / 2 + (bend if side == "right" else -bend) * 0.3
        pts = np.stack([(1 - t) ** 2 * xa + 2 * t * (1 - t) * mx + t ** 2 * xb,
                        (1 - t) ** 2 * ya + 2 * t * (1 - t) * ((ya + yb) / 2) + t ** 2 * yb], axis=1)
        c.path(pts, color=color, width=0.8, arrow="->")


def pack(c, x, y, w=0.36, h=0.5, label="100"):
    """A pack of 100 pencils from the front: a box with the tips of the pencils on top and its count on it."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=THIN, fill=FILL)
    n = 5
    for k in range(n):
        px = x + (k + 0.5) * w / n
        c.polygon([(px - 0.03, y + h), (px + 0.03, y + h), (px, y + h + 0.07)], color="ink", width=0.3,
                  fill=tint("accent", 0.85))
    if label:
        c.label((x + w / 2, y + h / 2), label, pos="center", size="scriptsize")


assert digits_in(36, 4) == [" ", " ", "3", "6"]
