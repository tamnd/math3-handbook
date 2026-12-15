"""The kit of S3 Multiplying and Dividing: the pictures that the chapters of S3 share. It has no figure of its own.

Every helper draws on a Canvas of mhb.figlib, in the units of the canvas (one unit is about a centimetre at print
size), and draws exactly the number of things that it gets: a call with 3 hundreds, 4 tens and 7 ones draws 3 flats,
4 rods and 7 small cubes. The helpers give back what a figure needs next, as a width or the places of the digits.

The style is the one of the school kit (mhb.figlib.school): outlines in ink, fills in tints of the accent, and a
second kind of thing (a new ten, the coins that come back) in white with the same outline, so that a picture reads
in grey. Words in a picture are short names ("hundreds", "Lan"); the captions say the rest.

The helpers:
    stick, bundle, big_bundle              sticks, bundles of ten and a bundle of ten bundles
    flat, rod, cube, blocks                base ten blocks: a hundred, a ten and a one
    place_chart                            a chart with the columns hundreds, tens and ones
    columns                                a sum or a difference written in columns, with carried and crossed digits
    line_with_ticks, open_line, hop        number lines with ticks, and the empty line with hops
    clock                                  a clock that shows hours and minutes
    ruler                                  a ruler in centimetres
    coin, note                             money: round coins and paper notes with their values
    child                                  Lan, Ben and Kim
    group, group_points                    an equal group: counters on a plate
    squares, cells                         a rectangle of unit squares, and a shape made of unit squares
    berry, apple, plate, bag, fact_triangle    things to share, and the triangle of a fact family
    bar_graph                              a bar graph with a scale, standing or on its side
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8          # outlines of things
THIN = 0.5          # inner lines
FILL = tint("accent", 0.55)     # the fill of the first kind of thing
LIGHT = tint("accent", 0.85)    # a light region, as a column that a step works on
NAMES = ("hundreds", "tens", "ones")


# ---------------------------------------------------------------------------------------------- sticks
def stick(c, x: float, y: float, h: float = 1.6, w: float = 0.09, fill: str = FILL):
    """A counting stick standing on (x, y), with its middle at x."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.02, color="ink", width=0.4, fill=fill)


def bundle(c, x: float, y: float, h: float = 1.6, fill: str = FILL, w: float = 0.085) -> float:
    """A bundle of exactly ten sticks with a band round its middle, standing on (x, y) with its left edge at x.
    Gives back the width."""
    for k in range(10):
        stick(c, x + (k + 0.5) * w, y, h, w, fill)
    c.polygon([(x - 0.03, y + 0.45 * h), (x + 10 * w + 0.03, y + 0.45 * h), (x + 10 * w + 0.03, y + 0.55 * h),
               (x - 0.03, y + 0.55 * h)], color=None, fill="ink")
    return 10 * w


def big_bundle(c, x: float, y: float, h: float = 1.6, fill: str = FILL, w: float = 0.42) -> float:
    """Ten bundles of ten, side by side and held by two long bands: a hundred sticks. Each bundle of the ten is
    drawn as one block of width w, with its ten sticks as lines in it when w is 0.3 or more, so that the picture
    stays clear when it is small.
    Gives back the width."""
    gap = 0.04
    for k in range(10):
        x0 = x + k * (w + gap)
        c.polygon([(x0, y), (x0 + w, y), (x0 + w, y + h), (x0, y + h)], color="ink", width=0.5, fill=fill)
        if w >= 0.3:
            for j in range(1, 10):
                c.segment((x0 + j * w / 10, y), (x0 + j * w / 10, y + h), color="ink", width=0.2)
    x1 = x + 10 * w + 9 * gap
    for yy in (0.25, 0.75):
        c.polygon([(x - 0.05, y + (yy - 0.035) * h), (x1 + 0.05, y + (yy - 0.035) * h),
                   (x1 + 0.05, y + (yy + 0.035) * h), (x - 0.05, y + (yy + 0.035) * h)], color=None, fill="ink")
    return x1 - x


# ---------------------------------------------------------------------------------------------- base ten blocks
def _square(c, x, y, a, fill, width=LINE):
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], color="ink", width=width, fill=fill)


def flat(c, x: float, y: float, u: float = 0.16, fill: str = FILL):
    """A flat: a hundred small squares in a 10 by 10 square, with its lower left corner at (x, y)."""
    _square(c, x, y, 10 * u, fill)
    for k in range(1, 10):
        c.segment((x + k * u, y), (x + k * u, y + 10 * u), color="ink", width=0.25)
        c.segment((x, y + k * u), (x + 10 * u, y + k * u), color="ink", width=0.25)


def rod(c, x: float, y: float, u: float = 0.16, fill: str = FILL):
    """A rod: ten small squares in a column, standing on (x, y)."""
    c.polygon([(x, y), (x + u, y), (x + u, y + 10 * u), (x, y + 10 * u)], color="ink", width=LINE, fill=fill)
    for k in range(1, 10):
        c.segment((x, y + k * u), (x + u, y + k * u), color="ink", width=0.25)


def cube(c, x: float, y: float, u: float = 0.16, fill: str = FILL):
    """A one: a small square with its lower left corner at (x, y)."""
    _square(c, x, y, u, fill)


def blocks(c, hundreds: int = 0, tens: int = 0, ones: int = 0, at=(0.0, 0.0), u: float = 0.16, gap: float = 0.28,
           fill: str = FILL, new: tuple[int, int, int] = (0, 0, 0), ones_col: int = 5) -> float:
    """Base ten blocks standing on `at`, left to right: the flats, the rods, then the ones in columns of `ones_col`
    (so ten ones make two full columns of five). The last new[0] flats, new[1] rods and new[2] ones are white: they
    are the ones that a step adds. Gives back the width."""
    x, y = at
    for i in range(hundreds):
        flat(c, x, y, u, "white" if i >= hundreds - new[0] else fill)
        x += 10 * u + gap
    for i in range(tens):
        rod(c, x, y, u, "white" if i >= tens - new[1] else fill)
        x += u + gap * 0.55
    if tens:
        x += gap * 0.45
    step = u + 0.05
    for i in range(ones):
        col, r = divmod(i, ones_col)
        cube(c, x + col * step, y + r * step, u, "white" if i >= ones - new[2] else fill)
    if ones:
        x += ((ones - 1) // ones_col + 1) * step - 0.05 + gap
    return x - gap - at[0]


def blocks_width(hundreds: int = 0, tens: int = 0, ones: int = 0, u: float = 0.16, gap: float = 0.28,
                 ones_col: int = 5) -> float:
    """The width that blocks() gives back, without drawing."""
    x = hundreds * (10 * u + gap) + tens * (u + gap * 0.55) + (gap * 0.45 if tens else 0)
    if ones:
        x += ((ones - 1) // ones_col + 1) * (u + 0.05) - 0.05 + gap
    return x - gap


# ---------------------------------------------------------------------------------------------- place value chart
def place_chart(c, hundreds: int, tens: int, ones: int, at=(0.0, 0.0), colw=(2.6, 2.0, 1.5), h: float = 2.2,
                head: float = 0.6, digits: bool = True, u: float = 0.16, heads=NAMES, mark: int | None = None,
                new: tuple[int, int, int] = (0, 0, 0), size: str = "large", fs: float = 0.62,
                head_size: str = "normalsize") -> list[float]:
    """A place value chart: three columns with the names on top, the blocks of the number in its columns and, with
    digits=True, the digit of each column under it. A flat is fs times the size of a flat at the unit u. mark=0, 1
    or 2 tints the column of the hundreds, tens or ones; the last new[k] blocks of column k are white. A count of 10
    or more in a column is drawn as it is (it is not a digit yet). The blocks fill each column in rows from the top
    (the ones in rows of at most 5), and the drawing stops with an error when they do not fit. Gives back the middle
    x of each column."""
    x0, y0 = at
    xs = [x0, x0 + colw[0], x0 + colw[0] + colw[1], x0 + sum(colw)]
    mids = [(xs[i] + xs[i + 1]) / 2 for i in range(3)]
    if mark is not None:
        c.polygon([(xs[mark], y0), (xs[mark + 1], y0), (xs[mark + 1], y0 + h), (xs[mark], y0 + h)], color=None,
                  fill=LIGHT)
    for i in range(3):
        c.polygon([(xs[i], y0 + h), (xs[i + 1], y0 + h), (xs[i + 1], y0 + h + head), (xs[i], y0 + h + head)],
                  color="ink", width=THIN, fill=tint("accent", 0.9))
        c.text((mids[i], y0 + h + head / 2), heads[i], size=head_size)
    c.polygon([(xs[0], y0), (xs[3], y0), (xs[3], y0 + h + head), (xs[0], y0 + h + head)], color="ink", width=LINE)
    for i in (1, 2):
        c.segment((xs[i], y0), (xs[i], y0 + h + head), color="ink", width=THIN)
    counts = (hundreds, tens, ones)
    pad = 0.18
    a = 10 * u * fs
    sizes = ((a, a, 0.12), (u, 10 * u, 0.08), (u, u, 0.06))      # width, height and gap of a block
    for i, n in enumerate(counts):
        if not n:
            continue
        bw, bh, g = sizes[i]
        per_row = int((colw[i] - 2 * pad + g + 1e-9) // (bw + g))
        if i == 2:
            per_row = min(per_row, 5)
        rows = -(-n // max(per_row, 1))
        if per_row < 1 or rows * (bh + g) - g > h - 2 * pad + 1e-9:
            raise ValueError(f"place_chart: {n} {NAMES[i]} do not fit in a column of {colw[i]} by {h}")
        used = min(n, per_row) * (bw + g) - g
        left = (xs[i] + xs[i + 1] - used) / 2
        for k in range(n):
            r, q = divmod(k, per_row)
            x = left + q * (bw + g)
            y = y0 + h - pad - bh - r * (bh + g)
            f = "white" if k >= n - new[i] else FILL
            if i == 0:
                flat(c, x, y, a / 10, f)
            elif i == 1:
                rod(c, x, y, u, f)
            else:
                cube(c, x, y, u, f)
    if digits:
        for i, n in enumerate(counts):
            c.label((mids[i], y0 - 0.15), str(n), pos="below", size=size, gap=2)
    return mids


# ---------------------------------------------------------------------------------------------- columns
def columns(c, rows: list[str], op: str = "+", result: str | None = None, at=(0.0, 0.0), cw: float = 0.62,
            rh: float = 0.78, carries: dict[int, str] | None = None, crossed: dict[tuple[int, int], str] | None = None,
            mark: int | None = None, heads: bool = False, size: str = "Large", ncols: int | None = None,
            hide: set[int] | None = None, boxes: set[int] | None = None) -> dict:
    """A sum or a difference written in columns, as on paper. rows are the numbers as strings, right aligned; op is
    written left of the last row; result goes under the line (None: no line, "" : an empty line to fill in).
    Column 0 is the ones, 1 the tens, 2 the hundreds. carries[k] is a small digit written over column k (a ten or a
    hundred that was carried, in the accent). crossed[(r, k)] crosses out the digit of row r in column k and writes
    the new digit over it. mark tints a column. heads writes h, t and o over the columns. hide is a set of result
    columns left empty; boxes draws an empty box in each result column of the set. Gives back the places: "x" (the
    middle of each column) and "y" (the base line of each row, the result last)."""
    carries = carries or {}
    crossed = crossed or {}
    hide = hide or set()
    boxes = boxes or set()
    n = ncols or max(len(r) for r in rows + ([result] if result else []))
    x0, y0 = at
    xs = [x0 - (k + 0.5) * cw for k in range(n)]           # column k, from the right edge at x0
    nrows = len(rows) + (1 if result is not None else 0)
    ys = [y0 - i * rh for i in range(nrows)]
    top = y0 + 0.55 * rh + (0.5 * rh if carries or any(crossed) else 0) + (0.55 if heads else 0)
    if mark is not None:
        bottom = ys[-1] - 0.45 * rh
        c.polygon([(xs[mark] - cw / 2, bottom), (xs[mark] + cw / 2, bottom), (xs[mark] + cw / 2, top - 0.05),
                   (xs[mark] - cw / 2, top - 0.05)], color=None, fill=LIGHT)
    if heads:
        for k in range(min(n, 3)):
            c.text((xs[k], top - 0.3), "oth"[k], size="normalsize", color="muted")
    for r, s in enumerate(rows):
        for k, ch in enumerate(reversed(s)):
            p = (xs[k], ys[r])
            c.label(p, ch, pos="center", size=size)
            if (r, k) in crossed:
                c.segment((p[0] - 0.22, p[1] - 0.25), (p[0] + 0.22, p[1] + 0.25), color="accent", width=1.0)
                c.label((p[0] + 0.02, p[1] + 0.52 * rh), crossed[(r, k)], pos="center", size="normalsize",
                        color="accent")
    for k, d in carries.items():
        c.label((xs[k], ys[0] + 0.62 * rh), d, pos="center", size="normalsize", color="accent")
    c.label((xs[n - 1] - 0.75 * cw, ys[len(rows) - 1]), "+" if op == "+" else "-", pos="center", size=size)
    if result is not None:
        yl = ys[len(rows) - 1] - 0.5 * rh
        c.segment((xs[n - 1] - 1.1 * cw, yl), (x0 + 0.1, yl), color="ink", width=1.1)
        for k, ch in enumerate(reversed(result)):
            if k not in hide:
                c.label((xs[k], ys[-1]), ch, pos="center", size=size, color="ink")
        for k in boxes:
            c.rounded_rect(xs[k] - 0.26, ys[-1] - 0.3, xs[k] + 0.26, ys[-1] + 0.3, 0.05, color="muted",
                           width=THIN, dash="densely dashed")
    c.path([(xs[n - 1] - 1.2 * cw, top), (x0 + 0.15, top)], color=None)      # keeps the frame steady
    return {"x": xs, "y": ys}


# ---------------------------------------------------------------------------------------------- number lines
def line_with_ticks(c, a: int, b: int, scale: float, step: int, every: int = 1, y: float = 0.0, x0: float = 0.0,
                    size: str = "normalsize", small: int | None = None, arrows: str = "->", labels=True,
                    over: float = 0.35) -> callable:
    """A number line from a to b, with a long tick and a number at each `every`-th multiple of `step` and short
    ticks at each multiple of `small`. scale is the length of one unit of the line. Gives back the function that
    turns a number into its x."""
    def X(v: float) -> float:
        return x0 + (v - a) * scale

    c.path([(X(a) - (over if "<" in arrows else 0), y), (X(b) + over, y)], color="ink", width=0.6, arrow=arrows)
    if small:
        for v in range(a, b + 1, small):
            if (v - a) % step:
                c.segment((X(v), y - 0.09), (X(v), y + 0.09), color="ink", width=0.4)
    for i, v in enumerate(range(a, b + 1, step)):
        big = i % every == 0
        c.segment((X(v), y - (0.17 if big else 0.12)), (X(v), y + (0.17 if big else 0.12)), color="ink",
                  width=0.7 if big else 0.5)
        if labels and big:
            c.label((X(v), y - 0.2), str(v), pos="below", size=size, gap=1.5)
    return X


def open_line(c, x0: float, x1: float, y: float = 0.0):
    """An empty number line: a line with no ticks, on which a child marks only the numbers it needs."""
    c.path([(x0, y), (x1, y)], color="ink", width=0.7)


def hop(c, xa: float, xb: float, y: float = 0.0, label: str = "", height: float | None = None, below: bool = False,
        size: str = "normalsize", color: str = "accent"):
    """A hop over a number line from xa to xb: an arc with an arrow tip and its label in the middle."""
    s = -1 if below else 1
    hh = height if height is not None else min(1.1, 0.35 + 0.12 * abs(xb - xa))
    t = np.linspace(0, 1, 41)
    pts = np.stack([xa + (xb - xa) * t, y + s * 4 * hh * t * (1 - t)], axis=1)
    c.path(pts[1:-1], color=color, width=1.0, arrow="->")
    if label:
        c.label(((xa + xb) / 2, y + s * hh), label, pos="below" if below else "above", size=size, color=color,
                gap=1.2)


def mark(c, x: float, y: float, text: str, below: bool = True, size: str = "normalsize", color: str = "ink"):
    """A short tick on a line and its number."""
    c.segment((x, y - 0.15), (x, y + 0.15), color=color, width=0.8)
    c.label((x, y - 0.18 if below else y + 0.18), text, pos="below" if below else "above", size=size, color=color,
            gap=1.5)


# ---------------------------------------------------------------------------------------------- clock
def clock(c, hour: int, minute: int, at=(0.0, 0.0), r: float = 1.3, numbers: bool = True, size: str = "normalsize",
          minute_marks: bool = True):
    """A clock face that shows hour:minute. The hour hand moves on with the minutes, as on a real clock: at 3:30 it is
    half of the way from 3 to 4. The hour hand is short and thick, the minute hand long and thin."""
    x, y = at
    c.circle((x, y), r, color="ink", width=1.4, fill="white")
    for k in range(60):
        if not minute_marks and k % 5:
            continue
        a = math.pi / 2 - k * math.pi / 30
        t = 0.11 * r if k % 5 == 0 else 0.05 * r
        c.segment((x + (r - 0.04) * math.cos(a), y + (r - 0.04) * math.sin(a)),
                  (x + (r - 0.04 - t) * math.cos(a), y + (r - 0.04 - t) * math.sin(a)), color="ink",
                  width=0.8 if k % 5 == 0 else 0.3)
    if numbers:
        for k in range(1, 13):
            a = math.pi / 2 - k * math.pi / 6
            c.label((x + 0.74 * r * math.cos(a), y + 0.74 * r * math.sin(a)), str(k), pos="center", size=size)
    hpos = (hour % 12) + minute / 60
    ha = math.pi / 2 - hpos * math.pi / 6
    ma = math.pi / 2 - minute * math.pi / 30
    c.segment((x, y), (x + 0.45 * r * math.cos(ha), y + 0.45 * r * math.sin(ha)), color="ink", width=2.8)
    c.segment((x, y), (x + 0.64 * r * math.cos(ma), y + 0.64 * r * math.sin(ma)), color="accent", width=1.4)
    c.circle((x, y), 0.06 * r, color=None, fill="ink")


# ---------------------------------------------------------------------------------------------- ruler
def ruler(c, cm: int, at=(0.0, 0.0), unit: float = 1.0, h: float = 0.9, mm: bool = True, size: str = "footnotesize",
          start: int = 0):
    """A ruler with the marks 0 to cm, one centimetre apart (unit long), and the millimetre marks with mm=True.
    The edge with the marks is at the top, at y = at[1] + h, so a thing to measure lies on top of it. The number 0
    stands a little way in from the left end, as on a real ruler. Gives back the function that turns a number of
    centimetres into its x."""
    x0, y0 = at
    pad = 0.35 * unit

    def X(v: float) -> float:
        return x0 + pad + (v - start) * unit

    c.polygon([(x0, y0), (X(start + cm) + pad, y0), (X(start + cm) + pad, y0 + h), (x0, y0 + h)], color="ink",
              width=LINE, fill=tint("accent", 0.88))
    top = y0 + h
    for v in range(start, start + cm + 1):
        c.segment((X(v), top), (X(v), top - 0.38 * h), color="ink", width=0.6)
        c.label((X(v), top - 0.4 * h), str(v), pos="below", size=size, gap=1)
        if v < start + cm and mm:
            for k in range(1, 10):
                ln = 0.25 * h if k == 5 else 0.14 * h
                c.segment((X(v + k / 10), top), (X(v + k / 10), top - ln), color="ink", width=0.25)
    return X


# ---------------------------------------------------------------------------------------------- money
COIN_SIZE = {1: 0.78, 2: 0.86, 5: 0.94, 10: 1.02}


def coin(c, p, value: int, s: float | None = None, fill: str = FILL, size: str = "normalsize"):
    """A coin with its value. The coins grow a little with their values (1, 2, 5, 10), so they differ in shape too."""
    d = s if s is not None else COIN_SIZE.get(value, 1.0)
    c.circle(p, d / 2, color="ink", width=LINE, fill=fill)
    c.circle(p, 0.39 * d, color="ink", width=0.35)
    c.label(p, str(value), pos="center", size=size, math=False)


def note(c, p, value: int, w: float = 2.0, h: float = 1.0, fill: str | None = None, size: str = "large"):
    """A paper note with its value, centred at p: a rectangle with an inner frame, a round mark on the left and the
    value on the right. Keep w at least 2 h, so that the value has room."""
    x, y = p
    f = fill if fill is not None else tint("accent", 0.75)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color="ink", width=LINE, fill=f)
    c.rounded_rect(x - w / 2 + 0.1, y - h / 2 + 0.1, x + w / 2 - 0.1, y + h / 2 - 0.1, 0.04, color="ink", width=0.3)
    c.circle((x - w / 4, y), 0.24 * h, color="ink", width=0.35, fill="white")
    c.label((x + w / 6, y), str(value), pos="center", size=size, math=False)


# ---------------------------------------------------------------------------------------------- children
def child(c, x: float, y: float, name: str = "", s: float = 1.6, label: bool = True, size: str = "large"):
    """Lan, Ben or Kim standing on (x, y): a round head and a body, as in S1. Lan has two buns of hair, Ben a cap
    and Kim a bow, so the three differ in shape and not only in tint."""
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


# ---------------------------------------------------------------------------------------------- groups and squares
def group_points(n: int, step: float = 0.3) -> list[tuple[float, float]]:
    """The places of n counters on a plate, centred on (0, 0): rows of at most 3 for n up to 9, else rows of 4 or 5."""
    cols = 1 if n <= 1 else 2 if n in (2, 4) else 3 if n <= 9 else 4 if n <= 12 else 5
    rows = math.ceil(n / cols)
    pts = []
    for k in range(n):
        i, j = divmod(k, cols)
        inrow = min(cols, n - i * cols)
        pts.append(((j - (inrow - 1) / 2) * step, ((rows - 1) / 2 - i) * step))
    return pts


def group(c, p, n: int, r: float | None = None, step: float = 0.3, dot: float = 0.11, fill: str = FILL,
          plate: bool = True, plate_fill: str = "white"):
    """An equal group: n counters on a round plate centred at p. Gives back the radius of the plate."""
    x, y = p
    pts = group_points(n, step)
    if r is None:
        far = max((math.hypot(a, b) for a, b in pts), default=0.0)
        r = max(far + dot + 0.12, 0.35)
    if plate:
        c.circle((x, y), r, color="ink", width=LINE, fill=plate_fill)
    for a, b in pts:
        c.circle((x + a, y + b), dot, color="ink", width=THIN, fill=fill)
    return r


def squares(c, rows: int, cols: int, at=(0.0, 0.0), u: float = 0.5, fill: str = FILL, width: float = THIN,
            outline: float = LINE):
    """A rectangle of rows times cols unit squares of side u, with its top left corner at `at`. Gives back the
    width and the height."""
    x0, y0 = at
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * u, y0 - i * u
            c.polygon([(x, y), (x + u, y), (x + u, y - u), (x, y - u)], color="ink", width=width, fill=fill)
    c.polygon([(x0, y0), (x0 + cols * u, y0), (x0 + cols * u, y0 - rows * u), (x0, y0 - rows * u)], color="ink",
              width=outline)
    return cols * u, rows * u



def cells(c, places, at=(0.0, 0.0), u: float = 0.5, fill: str = FILL, width: float = THIN) -> int:
    """A shape made of unit squares of side u: one square for each (row, column) in places, row 0 at the top and
    column 0 at the left, with the top left corner of square (0, 0) at `at`. Gives back the number of squares."""
    x0, y0 = at
    for i, j in places:
        x, y = x0 + j * u, y0 - i * u
        c.polygon([(x, y), (x + u, y), (x + u, y - u), (x, y - u)], color="ink", width=width, fill=fill)
    return len(set(places))

# ---------------------------------------------------------------------------------------------- sharing
def berry(c, x: float, y: float, s: float = 0.32, fill: str = FILL):
    """A strawberry of height about s, centred at (x, y): a round body that narrows to a point at the bottom, and a
    dark leaf on top."""
    pts = [(x + 0.5 * s * math.cos(t), y + 0.12 * s + 0.4 * s * math.sin(t)) for t in np.linspace(0, math.pi, 13)]
    pts += [(x, y - 0.5 * s)]
    c.polygon(pts, color="ink", width=THIN, fill=fill)
    top = y + 0.52 * s
    c.polygon([(x - 0.22 * s, top - 0.04 * s), (x, top + 0.1 * s), (x + 0.22 * s, top - 0.04 * s), (x, top - 0.1 * s)],
              color="ink", width=THIN, fill=tint("accent", 0.25))


def apple(c, x: float, y: float, r: float = 0.2, fill: str = FILL):
    """An apple of radius r centred at (x, y), with a stem and a leaf."""
    c.circle((x, y), r, color="ink", width=THIN, fill=fill)
    c.segment((x, y + r * 0.8), (x + 0.1 * r, y + 1.35 * r), color="ink", width=LINE)
    c.polygon([(x + 0.1 * r, y + 1.15 * r), (x + 0.5 * r, y + 1.4 * r), (x + 0.75 * r, y + 1.2 * r),
               (x + 0.4 * r, y + 1.05 * r)], color="ink", width=THIN, fill=tint("accent", 0.25))


def plate(c, p, things: int, draw=None, r: float = 0.55, step: float = 0.3):
    """A round white plate of radius r centred at p, with `things` things on it, in the places of group_points().
    draw(c, x, y) draws one thing; the default is a strawberry. Gives back the number of things drawn."""
    draw = draw or (lambda cc, x, y: berry(cc, x, y))
    c.circle(p, r, color="ink", width=LINE, fill="white")
    for a, b in group_points(things, step):
        draw(c, p[0] + a, p[1] + b)
    return things


def bag(c, x: float, y: float, things: int, w: float = 0.9, h: float = 1.0, step: float = 0.3, draw=None) -> int:
    """A paper bag with its lower left corner at (x, y): a rectangle with a zigzag top, and `things` strawberries in
    it. Gives back the number of things drawn."""
    draw = draw or (lambda cc, a, b: berry(cc, a, b))
    n = 8
    top = [(x + w - k * w / n, y + h + (0.08 if k % 2 else 0.0)) for k in range(n + 1)]
    c.polygon([(x, y), (x + w, y)] + top, color="ink", width=LINE, fill="white")
    for a, b in group_points(things, step):
        draw(c, x + w / 2 + a, y + h / 2 + b - 0.05)
    return things


def fact_triangle(c, top: int, left: int, right: int, at=(0.0, 0.0), side: float = 2.2, hide: str | None = None):
    """The card of a fact family: a triangle with the product at the top corner and the two factors at the bottom
    corners, its lower left corner at `at`. hide="top", "left" or "right" covers that number with a thumb."""
    x0, y0 = at
    hgt = side * math.sqrt(3) / 2
    corners = {"left": (x0 + 0.42, y0 + 0.3), "right": (x0 + side - 0.42, y0 + 0.3),
               "top": (x0 + side / 2, y0 + hgt - 0.68)}
    c.polygon([(x0, y0), (x0 + side, y0), (x0 + side / 2, y0 + hgt)], color="ink", width=LINE, fill="white")
    for name, v in (("top", top), ("left", left), ("right", right)):
        px, py = corners[name]
        if name == hide:
            c.rounded_rect(px - 0.24, py - 0.2, px + 0.24, py + 0.28, 0.2, color="ink", width=THIN, fill=FILL)
            c.segment((px - 0.12, py + 0.12), (px + 0.12, py + 0.12), color="ink", width=THIN)
        else:
            c.text((px, py), str(v))



# ---------------------------------------------------------------------------------------------- bar graphs
def bar_graph(c, values, names, step: int, top: int, sh: float = 0.3, w: float = 0.6, gap: float = 0.4,
              side: bool = False, squares: bool = False, every: int = 1, title: str | None = None,
              size: str = "small", fill: str = FILL) -> list[float]:
    """A bar graph with its corner at (0, 0): a scale from 0 to `top` in steps of `step`, each step `sh` long, with
    a number at each `every`-th mark and a light line across the graph at each mark; one bar for each value, w wide
    with gaps of `gap`, and its name under it (or at its left when side is True, for bars on their side). With
    squares True the bars and the gaps are one step wide and light lines cut the graph into squares, as squared
    paper. The title is centred over the graph. Gives back the middle of each bar along the base line."""
    if squares:
        w = gap = sh
    n = len(values)
    length = gap + n * (w + gap)
    height = top / step * sh
    def P(a, b):                       # a along the base line, b along the scale
        return (b, a) if side else (a, b)

    for k in range(int(top / step) + 1):
        b = k * sh
        if k:
            c.segment(P(0, b), P(length, b), color="muted", width=0.25)
        c.segment(P(-0.08, b), P(0, b), color="ink", width=0.5)
        if k % every == 0:
            c.label(P(-0.12, b), str(k * step), pos="below" if side else "left", size=size, gap=1.0)
    if squares:
        for j in range(1, round(length / sh) + 1):
            c.segment(P(j * sh, 0), P(j * sh, height), color="muted", width=0.25)
    mids = []
    for i, (v, name) in enumerate(zip(values, names)):
        a0 = gap + ((n - 1 - i) if side else i) * (w + gap)      # on its side, the first bar is at the top
        b = v / step * sh
        c.polygon([P(a0, 0), P(a0 + w, 0), P(a0 + w, b), P(a0, b)], color="ink", width=LINE, fill=fill)
        mids.append(a0 + w / 2)
        if side:
            c.text((-0.15, a0 + w / 2), name, pos="left", size=size)
        else:
            c.text((a0 + w / 2, -0.3), name, size=size)
    c.path([P(0, height + 0.25), P(0, 0), P(length + 0.1, 0)], color="ink", width=0.8)
    if title:
        c.text((length / 2, height + 0.5) if not side else (height / 2, length + 0.45), title, size="normalsize")
    return mids

def check(name: str, got, want):
    """Stop the drawing when a count in the picture is not the count of the text."""
    if got != want:
        raise ValueError(f"{name}: the picture has {got}, the text says {want}")
