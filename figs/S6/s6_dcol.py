"""Decimal sums, differences and products written in columns, for S6 Chapters 4 and 5. A helper module, not a figure:
only the figure programs that import it depend on it, so the other pictures of S6 keep their records.

dcolumns() writes numbers with a decimal point one digit to a column, as on paper. With align="point" the points sit
under each other (adding and subtracting); with align="right" the last digits sit under each other (multiplying, and
the error of Chapter 4). A column is named by a whole number q: in "point" mode q is the place (0 the ones, 1 the tens,
-1 the tenths, -2 the hundredths); in "right" mode q counts the columns from the right, 0 first.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT  # noqa: E402


def _parts(s: str):
    """The digits of s without the point, and the number of digits after the point."""
    if "." in s:
        return s.replace(".", ""), len(s) - s.index(".") - 1
    return s, 0


def dcolumns(c, rows, op="+", result=None, at=(0.0, 0.0), cw=0.62, rh=0.8, align="point", carries=None,
             crossed=None, mark=None, hide=None, accent=None, size="Large", heads=False, result_point=True):
    """rows are the numbers as strings ("2.35", "1.40"); op is "+", "-" or "x", written left of the last row; result
    goes under a line (None: no line). carries[q] is a small digit over column q. crossed[(r, q)] crosses out the
    digit of row r in column q and writes the new digit over it. mark tints column q. hide is a set of result columns
    left empty. accent is a set of (r, q) digits drawn in the accent colour (r = len(rows) is the result). heads writes
    the names of the places over the columns ("point" mode only). result_point=False leaves out the point of the
    result (a step before it is written). Gives back the map from a column to its x."""
    carries = carries or {}
    crossed = crossed or {}
    hide = hide or set()
    accent = accent or set()
    allrows = list(rows) + ([result] if result is not None else [])
    parsed = [_parts(s) for s in allrows]

    def cols(r):
        d, p = parsed[r]
        return [(i - p if align == "point" else i, ch) for i, ch in enumerate(reversed(d))]

    qs = [q for r in range(len(allrows)) for q, _ in cols(r)]
    qmin, qmax = min(qs), max(qs)
    x0, y0 = at

    def X(q):
        return x0 - (q - qmin + 0.5) * cw

    ys = [y0 - i * rh for i in range(len(allrows))]
    top = y0 + 0.55 * rh + (0.5 * rh if carries or crossed else 0) + (0.5 if heads else 0)
    if mark is not None:
        bottom = ys[-1] - 0.45 * rh
        c.polygon([(X(mark) - cw / 2, bottom), (X(mark) + cw / 2, bottom), (X(mark) + cw / 2, top - 0.05),
                   (X(mark) - cw / 2, top - 0.05)], color=None, fill=LIGHT)
    if heads:
        names = {0: "o", 1: "t", -1: "t", -2: "h", -3: "th", 2: "h"}
        for q in range(qmin, qmax + 1):
            c.text((X(q), top - 0.3), names.get(q, ""), size="small", color="muted")
    for r in range(len(allrows)):
        is_result = result is not None and r == len(allrows) - 1
        for q, ch in cols(r):
            if is_result and q in hide:
                continue
            color = "accent" if (r, q) in accent else "ink"
            c.label((X(q), ys[r]), ch, pos="center", size=size, color=color)
            if (r, q) in crossed:
                p = (X(q), ys[r])
                c.segment((p[0] - 0.22, p[1] - 0.25), (p[0] + 0.22, p[1] + 0.25), color="accent", width=1.0)
                c.label((p[0] + 0.02, p[1] + 0.52 * rh), crossed[(r, q)], pos="center", size="normalsize",
                        color="accent")
        d, p = parsed[r]
        if p and not (is_result and not result_point):
            q_ones = 0 if align == "point" else p
            c.circle((X(q_ones) + cw / 2, ys[r] - 0.22 * rh), 0.045, color="ink", width=0.4, fill="ink")
    for q, dg in carries.items():
        c.label((X(q), ys[0] + 0.62 * rh), dg, pos="center", size="normalsize", color="accent")
    sign = {"+": "+", "-": "-", "x": r"\times"}[op]
    nrows = len(rows)
    c.label((X(qmax) - 0.85 * cw, ys[nrows - 1]), sign, pos="center", size=size)
    if result is not None:
        yl = ys[nrows - 1] - 0.5 * rh
        c.segment((X(qmax) - 1.2 * cw, yl), (X(qmin) + 0.6 * cw, yl), color="ink", width=1.1)
    c.path([(X(qmax) - 1.3 * cw, top), (X(qmin) + 0.7 * cw, top)], color=None)
    return X
