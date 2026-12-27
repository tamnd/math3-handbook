"""P5, Chapter 10, fig:gchn-capacity. The capacity of the Gaussian channel and the information for 2, 4 and 8 levels.

The m levels are equally likely and equally far apart, with the mean square P, and N = 1. The integral of
-q log q is a sum over a grid of the width 0.01. The program checks the entries of the table of the section.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HZ = 0.5 * math.log2(2 * math.pi * math.e)


def capacity(db):
    return 0.5 * math.log2(1 + 10 ** (db / 10))


def information(m, db):
    raw = np.array([2 * j - m + 1 for j in range(m)], dtype=float)
    levels = raw * math.sqrt(10 ** (db / 10) * 3 / (m * m - 1))
    y = np.arange(-levels[-1] - 9, levels[-1] + 9, 0.01)
    q = np.mean(np.exp(-(y[:, None] - levels[None, :]) ** 2 / 2), axis=1) / math.sqrt(2 * math.pi)
    return float(-np.sum(q * np.log2(q)) * 0.01) - HZ


TABLE = {0: (0.486, 0.495, 0.496, 0.500), 5: (0.859, 0.987, 0.996, 1.029), 10: (0.997, 1.582, 1.634, 1.730),
         15: (1.000, 1.964, 2.341, 2.514), 20: (1.000, 2.000, 2.901, 3.329)}
for db, row in TABLE.items():
    assert all(abs(information(m, db) - v) < 6e-4 for m, v in zip((2, 4, 8), row)), db
    assert abs(capacity(db) - row[3]) < 6e-4

ALT = ("A graph with the signal-to-noise ratio from 0 to 20 decibels on the horizontal axis and the bits for each use from "
       "0 to 3.5 on the vertical one. The curve C is the highest. It starts at 0.5 and ends at 3.33. Three lower "
       "curves stay near it at first and then become flat: the one for 2 levels at the height 1, the one for 4 levels at "
       "the height 2, and the one for 8 levels bends away near 15 decibels and reaches 2.9 at 20.")


@figure("p5-gchn-capacity", size=(FULL, 2.6), aspect="auto", alt=ALT)
def curves(c):
    dbs = [i / 4 for i in range(81)]
    c.axes(0, 5, 0, 3.4, xlabel=r"\mathrm{dB}", ylabel="", xticks=[1.25, 2.5, 3.75, 5],
           xticklabels=["5", "10", "15", "20"], yticks=[1, 2, 3], over=0.17)
    for m in (2, 4, 8):
        c.curve([(d / 4, information(m, d)) for d in dbs], color="ink", width=0.9)
    c.curve([(d / 4, capacity(d)) for d in dbs], color="accent", width=1.4)
    c.label((4, capacity(16)), "C", pos="above left", color="accent")
    for m, top in ((2, 1.0), (4, 2.0), (8, information(8, 19.6))):
        c.label((4.9, top), f"m = {m}", pos="below", size="footnotesize", gap=6 if m == 8 else 4)
