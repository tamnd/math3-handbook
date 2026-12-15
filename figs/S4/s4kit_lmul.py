"""Helpers for the figures of S4, Chapter 5 (long multiplication). It has no @figure, so it draws nothing by itself,
and its name does not start with _, so a change here draws again only the figures that import it.

    carries                  the small digits that a one-digit multiplication carries
    partials, long_mult      the rows of a long multiplication, and the written work in columns
    area                     an area model (a grid that is not to scale) with a product in each part
    squared                  a rectangle on squared paper, cut into parts along the lines of tens
    card                     a digit card for the game
    child                    Lan, Ben and Kim, as in S2 and S3
    check                    stop the drawing when a number of the picture is not the number of the text

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. The zeros that hold a place
in a row of a long multiplication are in the accent. Labels are short; the captions say the rest.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.7)
DARK = tint("accent", 0.4)
FILLS = (MID, LIGHT, tint("accent", 0.92), tint("accent", 0.62))


def check(name: str, got, want):
    """Stop the drawing when a number in the picture is not the number of the text."""
    if got != want:
        raise ValueError(f"{name}: the picture has {got}, the text says {want}")


def partials(top: int, bottom: int) -> list[int]:
    """The rows of the long multiplication top x bottom: top times each digit of bottom, from the ones, with the
    place value of the digit (46 x 25 gives [230, 920]). Their sum is the product."""
    rows = [top * int(d) * 10 ** k for k, d in enumerate(reversed(str(bottom)))]
    assert sum(rows) == top * bottom
    return rows


def carries(top: int, d: int) -> dict[int, str]:
    """The carries of top x d (one digit d), column by column from the ones: {column: digit carried into it}, for
    the carries that are not 0. 3 x 246 gives {1: "1", 2: "1"}."""
    out, carry = {}, 0
    for k, ch in enumerate(reversed(str(top))):
        carry = (int(ch) * d + carry) // 10
        if carry and k + 1 < len(str(top)):
            out[k + 1] = str(carry)
    return out


def _digits(c, s, y, xs, size, color="ink", zeros=0, zero_color="accent"):
    """The digits of s, right aligned on the columns xs; the last `zeros` digits in zero_color."""
    for k, ch in enumerate(reversed(s)):
        c.label((xs[k], y), ch, pos="center", size=size, color=zero_color if k < zeros else color)


def long_mult(c, top: int, bottom: int, at=(0.0, 0.0), cw: float = 0.55, rh: float = 0.72, size: str = "Large",
              rows: list[str] | None = None, result: str | None = None, carries: dict[int, str] | None = None,
              zero_color: str = "accent", ncols: int | None = None, mark_row: int | None = None,
              show: int | None = None, zeros: list[int] | None = None) -> dict:
    """top x bottom written in columns, as on paper. Column 0 is the ones; its right edge is at at[0]. Under the
    first line come the rows (top times each digit of bottom, with the zeros that hold the places in zero_color),
    then a second line and the sum. With one digit in bottom there is one row and no second line. rows and result
    replace the computed ones (to show an error). carries[k] is a small digit over column k of the top number.
    mark_row tints the band of one row. show draws only the first `show` rows and no sum. zeros[i] is the number of
    digits at the right end of row i in zero_color (by default i, the zeros that hold the places). Gives back the places
    {"x": columns, "y": base lines}."""
    good = partials(top, bottom)
    strs = rows if rows is not None else [str(v) for v in good]
    one = len(str(bottom)) == 1
    total = result if result is not None else str(sum(int(s) for s in strs))
    if rows is None:
        assert int(total) == top * bottom
    n = ncols or max(len(s) for s in strs + [total, str(top), str(bottom)])
    x0, y0 = at
    xs = [x0 - (k + 0.5) * cw for k in range(n + 1)]
    ys = [y0, y0 - rh]
    times_col = len(str(bottom))
    plus_col = max(len(s) for s in strs)
    left = xs[max(n - 1, times_col, plus_col if not one else 0)] - 0.6 * cw
    if carries:
        for k, d in carries.items():
            c.label((xs[k], y0 + 0.6 * rh), d, pos="center", size="normalsize", color="accent")
    _digits(c, str(top), ys[0], xs, size)
    _digits(c, str(bottom), ys[1], xs, size)
    c.label((xs[times_col] - 0.15 * cw, ys[1]), r"\times", pos="center", size=size)
    yl = ys[1] - 0.5 * rh
    c.segment((left, yl), (x0 + 0.1, yl), color="ink", width=1.1)
    zs = zeros if zeros is not None else ([i for i in range(len(strs))] if rows is None else [0] * len(strs))
    k_show = len(strs) if show is None else show
    for i, s in enumerate(strs[:k_show]):
        y = ys[1] - (i + 1) * rh
        ys.append(y)
        if mark_row == i:
            c.polygon([(left, y - 0.45 * rh), (x0 + 0.1, y - 0.45 * rh), (x0 + 0.1, y + 0.45 * rh),
                       (left, y + 0.45 * rh)], color=None, fill=LIGHT)
        _digits(c, s, y, xs, size, zeros=zs[i], zero_color=zero_color)
    if not one and show is None:
        y_last = ys[-1]
        c.label((xs[plus_col] - 0.1 * cw, y_last), "+", pos="center", size=size)
        yl2 = y_last - 0.5 * rh
        c.segment((left, yl2), (x0 + 0.1, yl2), color="ink", width=1.1)
        y = y_last - rh
        ys.append(y)
        _digits(c, total, y, xs, size)
    c.path([(left - 0.2, y0 + (0.95 if carries else 0.45) * rh), (x0 + 0.2, y0 + 0.45 * rh)], color=None)
    return {"x": xs, "y": ys}


def area(c, cols: list[int], rows: list[int], widths: list[float], heights: list[float], at=(0.0, 0.0),
         size: str = "Large", head: str = "large", blanks=(), fills=None, products: bool = True) -> dict:
    """An area model for (sum of cols) x (sum of rows), not to scale: a column of width widths[j] for each part
    cols[j] of the top number, a row of height heights[i] for each part rows[i] of the side number. Each cell holds
    its product cols[j] x rows[i]; a cell (i, j) in blanks holds an empty box. The parts are written over the columns
    and left of the rows. The top left corner is at `at`. Gives back the cell centres and the products."""
    x0, y0 = at
    xe = [x0 + sum(widths[:j]) for j in range(len(widths) + 1)]
    ye = [y0 - sum(heights[:i]) for i in range(len(heights) + 1)]
    cells = {}
    for i, r in enumerate(rows):
        for j, k in enumerate(cols):
            f = (fills[i][j] if fills else FILLS[(i + j) % 2])
            c.polygon([(xe[j], ye[i + 1]), (xe[j + 1], ye[i + 1]), (xe[j + 1], ye[i]), (xe[j], ye[i])], color="ink",
                      width=LINE, fill=f)
            p = ((xe[j] + xe[j + 1]) / 2, (ye[i] + ye[i + 1]) / 2)
            cells[(i, j)] = (p, k * r)
            if (i, j) in blanks:
                c.rounded_rect(p[0] - 0.35, p[1] - 0.25, p[0] + 0.35, p[1] + 0.25, 0.05, color="muted", width=THIN,
                               dash="densely dashed", fill="white")
            elif products:
                c.label(p, str(k * r), pos="center", size=size)
    for j, k in enumerate(cols):
        c.label(((xe[j] + xe[j + 1]) / 2, y0 + 0.3), str(k), pos="center", size=head)
    for i, r in enumerate(rows):
        c.label((x0 - 0.35, (ye[i] + ye[i + 1]) / 2), str(r), pos="center", size=head)
    return {"cells": cells, "xe": xe, "ye": ye}


def squared(c, w: int, h: int, at=(0.0, 0.0), u: float = 0.2, cut_x=(), cut_y=(), fills=None):
    """A rectangle of w by h unit squares on squared paper, lower left corner at `at`. The lines of the squares are
    thin, every tenth line a little thicker, and the cuts (in squares from the left and from the top) are thick
    lines. The parts between the cuts are filled with fills[i][j] (rows from the top), or with alternate tints.
    Gives back the x of the edges and the y of the edges (from the top) of the parts."""
    x0, y0 = at
    xs = [0, *cut_x, w]
    ys = [0, *cut_y, h]
    for i in range(len(ys) - 1):
        for j in range(len(xs) - 1):
            f = fills[i][j] if fills else FILLS[(i + j) % 2]
            xa, xb = x0 + xs[j] * u, x0 + xs[j + 1] * u
            ya, yb = y0 + (h - ys[i + 1]) * u, y0 + (h - ys[i]) * u
            c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, fill=f)
    for k in range(1, w):
        wd = 0.5 if k % 10 == 0 else 0.2
        c.segment((x0 + k * u, y0), (x0 + k * u, y0 + h * u), color="ink", width=wd)
    for k in range(1, h):
        wd = 0.5 if (h - k) % 10 == 0 else 0.2
        c.segment((x0, y0 + k * u), (x0 + w * u, y0 + k * u), color="ink", width=wd)
    for k in cut_x:
        c.segment((x0 + k * u, y0), (x0 + k * u, y0 + h * u), color="ink", width=1.4)
    for k in cut_y:
        c.segment((x0, y0 + (h - k) * u), (x0 + w * u, y0 + (h - k) * u), color="ink", width=1.4)
    c.polygon([(x0, y0), (x0 + w * u, y0), (x0 + w * u, y0 + h * u), (x0, y0 + h * u)], color="ink", width=1.4)
    return [x0 + x * u for x in xs], [y0 + (h - y) * u for y in ys]


def card(c, x: float, y: float, text: str, w: float = 0.8, h: float = 1.1, fill: str = "white", size: str = "LARGE"):
    """A digit card with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + w, y + h, 0.1, color="ink", width=LINE, fill=fill)
    c.label((x + w / 2, y + h / 2), text, pos="center", size=size)


def child(c, x: float, y: float, name: str = "", s: float = 1.6, label: bool = True, size: str = "large"):
    """Lan, Ben or Kim standing on (x, y): a round head and a body, as in S2 and S3. Lan has two buns of hair, Ben a
    cap and Kim a bow, so the three differ in shape and not only in tint."""
    fills = {"Lan": tint("accent", 0.7), "Ben": tint("accent", 0.4), "Kim": tint("accent", 0.85)}
    fill = fills.get(name, tint("accent", 0.7))
    hx, hy, r = x, y + 0.92 * s, 0.25 * s
    dark = tint("accent", 0.25)
    if name == "Lan":
        for side in (-1, 1):
            c.circle((hx + side * r * 1.05, hy + r * 0.45), r * 0.38, color="ink", width=THIN, fill=dark)
    body = [(x - 0.3 * s, y), (x - 0.3 * s, y + 0.35 * s)]
    body += [(x + 0.3 * s * math.cos(t), y + 0.35 * s + 0.3 * s * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
    body += [(x + 0.3 * s, y)]
    c.polygon(body, color="ink", width=THIN, fill=fill)
    c.circle((hx, hy), r, color="ink", width=THIN, fill="white")
    for sx in (-1, 1):
        c.circle((hx + sx * 0.08 * s, hy + 0.03 * s), 0.025 * s, color=None, fill="ink")
    c.arc((hx, hy - 0.03 * s), 0.085 * s, 200, 340, color="ink", width=THIN)
    if name == "Ben":
        cap = [(hx + r * 1.02 * math.cos(t), hy + r * 0.25 + r * 1.02 * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
        c.polygon(cap, color="ink", width=THIN, fill=dark)
        c.polygon([(hx + r * 0.6, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.38),
                   (hx + r * 0.6, hy + r * 0.38)], color="ink", width=THIN, fill=dark)
    if name == "Kim":
        bx, by = hx + r * 0.55, hy + r * 0.95
        for sx in (-1, 1):
            c.polygon([(bx, by), (bx + sx * 0.2 * s / 1.6, by + 0.11 * s / 1.6), (bx + sx * 0.2 * s / 1.6,
                       by - 0.11 * s / 1.6)], color="ink", width=THIN, fill=dark)
        c.circle((bx, by), 0.045 * s / 1.6, color=None, fill="ink")
    if label and name:
        c.text((x, y - 0.3), name, size=size)
