"""The kit of S8, Chapter 4 (Input, rule, output: tables). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check          stops the build when a computed number is not the expected one
    run            runs a list of steps such as ("*", 3) and ("+", 1) on a number, and gives back every value
    card           a rounded card with a number on it
    io_table       an input-output table: a tinted first column with the row names, and cells for the entries
    hops           arcs over (or under) a row of cells, each with a label such as +4
    cardboard_box  Ben's machine: a box with flaps, a slot on each side and a question mark
    back_row       a row of machines that undo steps, from right to left, with the values over the belts
    taxi           a car with a taxi sign on its roof
"""

from __future__ import annotations

from mhb.figlib import style, tint
from mhb.figlib.school import car, machine_box

THIN = 0.5
LIGHT = tint("accent", 0.85)
BOX = tint("accent", 0.55)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def run(x: int, steps) -> list[int]:
    """The values on the belts when x goes through the steps: [x, after step 1, after step 2, ...]."""
    out = [x]
    for op, k in steps:
        if op == "*":
            x = x * k
        elif op == "+":
            x = x + k
        elif op == "-":
            x = x - k
        elif op == "/":
            if x % k:
                raise ValueError(f"{x} is not a multiple of {k}")
            x = x // k
        else:
            raise ValueError(op)
        out.append(x)
    return out


def card(c, p, text: str, w: float = 0.8, h: float = 0.65, fill="white", size: str = "large", dash=None):
    """A rounded card centred at p with `text` (math) on it."""
    kw = {"dash": dash} if dash else {}
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08, color="ink", width=0.8,
                   fill=fill, **kw)
    c.label(p, text, pos="center", size=size)


def io_table(c, rows: list[list[str]], at=(0, 0), w: float = 0.9, head: float = 1.6, h: float = 0.7,
             size: str = "large", shade=(), blank=()):
    """A table with the name of each row in a tinted first column of width `head`, and cells of width w. `at` is
    the upper left corner. The columns (counted from 1) in `shade` are tinted. The cells (row, column) in `blank`
    are dashed boxes to fill. An entry "" leaves its cell empty. Gives back the x of the middle of each column."""
    x0, y0 = at
    ncol = max(len(r) for r in rows) - 1
    mids = [x0 + head + (j + 0.5) * w for j in range(ncol)]
    for i, row in enumerate(rows):
        y = y0 - i * h
        c.polygon([(x0, y), (x0 + head, y), (x0 + head, y - h), (x0, y - h)], color="ink", width=THIN, fill=LIGHT)
        c.text((x0 + head / 2, y - h / 2), row[0], size=size)
        for j in range(ncol):
            x = x0 + head + j * w
            fill = LIGHT if (j + 1) in shade else "white"
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="ink", width=THIN, fill=fill)
            if (i, j + 1) in blank:
                c.rounded_rect(x + 0.14, y - h + 0.12, x + w - 0.14, y - 0.12, 0.05, color="accent", width=0.7,
                               dash="dashed")
            if j + 1 < len(row) and row[j + 1] != "":
                c.label((x + w / 2, y - h / 2), row[j + 1], pos="center", size=size)
    return mids


def hops(c, xs: list[float], y: float, labels: list[str], up: bool = True, color: str = "accent",
         size: str = "normalsize"):
    """Arcs from each x to the next, over the line y (up) or under it, each with its label."""
    for k in range(len(xs) - 1):
        a, b = xs[k], xs[k + 1]
        r = (b - a) / 2 - 0.06
        m = (a + b) / 2
        if up:
            c.arc((m, y), r, 25, 155, color=color, width=0.8)
            c.label((m, y + r * 0.95), labels[k], pos="above", size=size, color=color, gap=1.2)
        else:
            c.arc((m, y), r, 205, 335, color=color, width=0.8)
            c.label((m, y - r * 0.95), labels[k], pos="below", size=size, color=color, gap=1.2)


def cardboard_box(c, center, w: float = 2.4, h: float = 1.8):
    """Ben's machine: a cardboard box with two open flaps on top, a slot on each side, tape across the top and a
    large question mark. Gives back the points of the two slots (left, right)."""
    cx, cy = center
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, fill=BOX)
    # the side face, for depth
    d = 0.32
    c.polygon([(x1, y0), (x1 + d, y0 + d * 0.6), (x1 + d, y1 + d * 0.6), (x1, y1)], color="ink",
              width=style.VECTOR, fill=tint("accent", 0.4))
    # the two flaps, open
    c.polygon([(x0, y1), (x0 - 0.25, y1 + 0.45), (cx - 0.08, y1 + 0.5), (cx, y1)], color="ink", width=THIN,
              fill=tint("accent", 0.65))
    c.polygon([(cx, y1), (cx + 0.08, y1 + 0.5), (x1 + 0.3, y1 + 0.45), (x1, y1)], color="ink", width=THIN,
              fill=tint("accent", 0.65))
    # tape down the front
    c.polygon([(cx - 0.12, y1), (cx + 0.12, y1), (cx + 0.12, y1 - 0.35), (cx - 0.12, y1 - 0.35)], color=None,
              fill=tint("muted", 0.75))
    # the slots
    sl = (x0, cy - 0.15)
    sr = (x1, cy - 0.15)
    for x in (x0, x1):
        c.polygon([(x - 0.04, cy - 0.45), (x + 0.04, cy - 0.45), (x + 0.04, cy + 0.15), (x - 0.04, cy + 0.15)],
                  color="ink", width=THIN, fill="ink")
    c.label((cx, cy - 0.15), "?", pos="center", size="Huge")
    return sl, sr


def back_row(c, ops: list[str], values: list[str], y: float, xs_box: list[float], w: float = 1.4,
             size: str = "large"):
    """Machines that undo steps, working from right to left. The box of ops[i] is centred at xs_box[i]. values[0]
    is the number at the far right, and each next value is on the belt to the left of the next box (the boxes are
    taken from right to left)."""
    order = sorted(range(len(xs_box)), key=lambda i: -xs_box[i])
    right = max(xs_box) + w / 2 + 1.0
    for i in order:
        machine_box(c, (xs_box[i], y), ops[i], w=w, back=True)
    edges = [right] + [xs_box[i] for i in order]
    lefts = [xs_box[i] - w / 2 for i in order]
    rights = [xs_box[i] + w / 2 for i in order]
    # belts: from the right end into the first box, then between boxes, then out to the left
    starts = [right] + lefts
    ends = rights + [lefts[-1] - 1.0]
    for k, (a, b) in enumerate(zip(starts, ends)):
        c.arrow((a - (0.18 if k else 0.0), y), (b + 0.26 if k < len(order) else b, y), width=style.VECTOR,
                dash="dashed", color="ink")
        c.label(((a + b) / 2, y + 0.06), values[k], pos="above", size=size, gap=1.5, color="accent")
    return edges


def taxi(c, p, s: float = 1.4):
    """A car of length s standing at p, with a taxi sign on its roof."""
    car(c, p, s=s)
    x, y = p
    c.rounded_rect(x - 0.16 * s, y + 0.5 * s, x + 0.12 * s, y + 0.64 * s, 0.03, color="ink", width=THIN,
                   fill="white")
    c.text((x - 0.02 * s, y + 0.57 * s), "TAXI", size="tiny")
