"""T1, Chapter 11, fig:prt-record-primes. The number of digits of the largest known prime, from 1952 to 2024.

Each record is a Mersenne prime 2^p - 1 except 391581 · 2^216193 - 1 (1989). The digits of 2^p - 1 are
floor(p log10 2) + 1, which the program computes and checks against the 157 digits of 2^521 - 1 and the 41024320
digits of 2^136279841 - 1. The plot shows log10 of the digits by year; the records from 2^1398269 - 1 (November 1996)
on came from GIMPS; 2^1257787 - 1, found earlier in 1996 by Slowinski and Gage, did not.
"""

import math

from mhb.figlib import FULL, figure

RECORDS = [(1952, 521), (1952, 607), (1952, 1279), (1952, 2203), (1952, 2281), (1957, 3217), (1961, 4423),
           (1963, 9689), (1963, 9941), (1963, 11213), (1971, 19937), (1978, 21701), (1979, 23209), (1979, 44497),
           (1982, 86243), (1983, 132049), (1985, 216091), (1989, None), (1992, 756839), (1994, 859433),
           (1996, 1257787), (1996, 1398269), (1997, 2976221), (1998, 3021377), (1999, 6972593), (2001, 13466917),
           (2003, 20996011), (2004, 24036583), (2005, 25964951), (2005, 30402457), (2006, 32582657),
           (2008, 43112609), (2013, 57885161), (2016, 74207281), (2017, 77232917), (2018, 82589933),
           (2024, 136279841)]


def digits(p):
    return math.floor(p * math.log10(2)) + 1


DIG = [(y, digits(p) if p else 65087) for y, p in RECORDS]
assert DIG[0][1] == 157 and DIG[-1][1] == 41024320 and digits(216091) == 65050
assert all(a[1] < b[1] for a, b in zip(DIG, DIG[1:]))

ALT = ("Points for the record primes by year from 1952 to 2024, on a logarithmic scale of digits from 100 to 10^8. "
       "They climb from 157 digits in 1952 to about 13000 in 1979, about 400000 in 1996, and 41024320 digits in "
       "2024. The points from November 1996 on, found by GIMPS, are in a second colour.")


@figure("t1-prt-record-primes", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(1950, 2026, 2, 8, xlabel=r"\text{year}", ylabel=r"\log_{10} \text{digits}",
           xticks=[1960, 1980, 2000, 2020], yticks=[2, 3, 4, 5, 6, 7, 8], origin=(1950, 2), zero="", over=0.4)
    pts = [(y, math.log10(d)) for y, d in DIG]
    c.path([q for a, b in zip(pts, pts[1:]) for q in (a, (b[0], a[1]))] + [pts[-1]], color="light", width=0.5)
    first = [p for _, p in RECORDS].index(1398269)
    for i, (y, ld) in enumerate(pts):
        c.point((y, ld), color="series1" if i >= first else "series2", r=1.2)
    c.label(pts[0], r"2^{521} - 1", pos="right", size="tiny", color="series2")
    c.label(pts[-1], r"2^{136279841} - 1", pos="above left", size="tiny", color="series1")
    c.label((1996, math.log10(420921)), r"\text{GIMPS}", pos="above left", size="tiny", color="series1")
